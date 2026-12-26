//! Local-file ASR adapter. Call from a bounded background worker in a future UI.
//! No downloads, microphone capture, network, persistence or publishing here.
//! Native integration is unbuilt until the dependency/model gate is resolved.

pub mod domain;
mod engine;
mod model;

pub use engine::{AudioBuffer, DecodeResult, WhisperEngine};
pub use model::{ModelSpec, VerifiedModel, model_spec};
pub use whisper_rs::WHISPER_CPP_VERSION;

pub type Error = Box<dyn std::error::Error + Send + Sync>;
pub type Result<T> = std::result::Result<T, Error>;
