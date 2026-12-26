//! Dependency-free input and timestamp rules, independently testable with rustc.

/// Retain usable native text while explicitly reporting malformed UTF-8.
/// The caller must preserve original bytes when an error offset is returned.
pub fn decode_native_text(bytes: &[u8]) -> (String, Option<usize>) {
    match std::str::from_utf8(bytes) {
        Ok(text) => (text.to_owned(), None),
        Err(error) => (
            String::from_utf8_lossy(bytes).into_owned(),
            Some(error.valid_up_to()),
        ),
    }
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Backend {
    Cpu,
    Metal,
}

impl Backend {
    pub fn parse(value: &str) -> Result<Self, String> {
        match value {
            "cpu" => Ok(Self::Cpu),
            "metal" => Ok(Self::Metal),
            _ => Err("backend must be cpu or metal".into()),
        }
    }
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Language {
    Auto,
    English,
    Malayalam,
}

impl Language {
    pub fn parse(value: &str) -> Result<Self, String> {
        match value {
            "auto" => Ok(Self::Auto),
            "en" => Ok(Self::English),
            "ml" => Ok(Self::Malayalam),
            _ => Err("language must be auto, en or ml; translation is disabled".into()),
        }
    }

    pub fn code(self) -> Option<&'static str> {
        match self {
            Self::Auto => None,
            Self::English => Some("en"),
            Self::Malayalam => Some("ml"),
        }
    }
}

#[derive(Debug, Clone, Copy)]
pub struct DecodeOptions {
    pub threads: u16,
    pub language: Language,
}

impl DecodeOptions {
    pub fn validate(self) -> Result<Self, String> {
        if !(1..=16).contains(&self.threads) {
            return Err("threads must be between 1 and 16 for this bounded PoC".into());
        }
        Ok(self)
    }
}

#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Segment {
    pub start_ms: u64,
    pub end_ms: u64,
    pub raw_start_cs: i64,
    pub raw_end_cs: i64,
    pub text: String,
}

impl Segment {
    /// Whisper timestamps are centiseconds. Preserve raw bounds for audit.
    /// Allow at most one 10 ms timestamp quantum beyond the measured duration.
    pub fn from_centiseconds(
        start: i64,
        end: i64,
        duration_ms: u64,
        text: String,
    ) -> Result<Self, String> {
        if start < 0 || end < start || duration_ms == 0 {
            return Err("invalid segment order, negative time or empty audio".into());
        }
        let start_ms = (start as u64)
            .checked_mul(10)
            .ok_or("start timestamp overflow")?;
        let end_ms = (end as u64)
            .checked_mul(10)
            .ok_or("end timestamp overflow")?;
        if start_ms > duration_ms || end_ms > duration_ms.saturating_add(10) {
            return Err("segment is outside the audio duration".into());
        }
        Ok(Self {
            start_ms,
            end_ms: end_ms.min(duration_ms),
            raw_start_cs: start,
            raw_end_cs: end,
            text,
        })
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn malformed_native_text_is_reported_instead_of_crashing() {
        let (text, offset) = decode_native_text(b"hello\xff");
        assert_eq!(text, "hello\u{fffd}");
        assert_eq!(offset, Some(5));
        assert_eq!(decode_native_text("മലയാളം English".as_bytes()).1, None);
    }

    #[test]
    fn joining_native_bytes_can_recover_a_split_code_point() {
        let bytes = "ക".as_bytes();
        assert!(decode_native_text(&bytes[..2]).1.is_some());
        assert!(decode_native_text(&bytes[2..]).1.is_some());
        assert_eq!(decode_native_text(bytes), ("ക".into(), None));
    }

    #[test]
    fn rejects_translation_and_unknown_modes() {
        assert!(Language::parse("translate").is_err());
        assert!(Language::parse("en-US").is_err());
        assert!(Backend::parse("cuda").is_err());
        assert_eq!(Language::parse("ml").unwrap().code(), Some("ml"));
        assert_eq!(Language::parse("auto").unwrap().code(), None);
        assert_eq!(Backend::parse("cpu").unwrap(), Backend::Cpu);
    }

    #[test]
    fn bounds_worker_threads() {
        for n in [0, 17, u16::MAX] {
            assert!(
                DecodeOptions {
                    threads: n,
                    language: Language::Auto
                }
                .validate()
                .is_err()
            );
        }
        assert!(
            DecodeOptions {
                threads: 4,
                language: Language::Auto
            }
            .validate()
            .is_ok()
        );
    }

    #[test]
    fn converts_units_and_preserves_malayalam() {
        let segment = Segment::from_centiseconds(12, 134, 2000, "നമസ്കാരം hello".into()).unwrap();
        assert_eq!((segment.start_ms, segment.end_ms), (120, 1340));
        assert_eq!(segment.text, "നമസ്കാരം hello");
    }

    #[test]
    fn rejects_negative_reversed_overflow_and_outside_bounds() {
        for (a, b, duration) in [
            (-1, 1, 100),
            (2, 1, 100),
            (0, 12, 100),
            (11, 11, 100),
            (0, 0, 0),
            (0, i64::MAX, 100),
        ] {
            assert!(Segment::from_centiseconds(a, b, duration, String::new()).is_err());
        }
    }

    #[test]
    fn records_rounding_instead_of_hiding_raw_times() {
        let segment = Segment::from_centiseconds(0, 10, 99, String::new()).unwrap();
        assert_eq!(segment.end_ms, 99);
        assert_eq!(segment.raw_end_cs, 10);
    }
}
