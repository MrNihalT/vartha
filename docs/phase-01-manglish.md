# Offline mixed speech trial • 27 December 2026

> This experiment is available through the [speech lab](live-test.md). The current comparison uses [Bilingual and Full phrases](bilingual.md#review-across-adjacent-sections).

The [Manglish fine-tune](https://huggingface.co/jona276/whisper-small-manglish/tree/9a5c02b69f9b53ca2c348e55ab0fa5232d18da62) targets Malayalam–English switches. It is a candidate for mixed recordings. Its published evaluation is limited to its own benchmark. No human reference or independent listening review exists here. No WER, CER, default selection or language fidelity claim. Phase 01 remains BLOCKED.

## Local setup

On this Mac the verified files and CPU CLI already exist. For a fresh development setup provision the original multilingual Small GGML file first. Use the pinned source URL in [the registry](../models/manifest.json) to place model.safetensors under models/weights/manglish/. Only the following conversion and build are needed after provisioning.

```sh
python3 scripts/convert_manglish.py
export CARGO_HOME="$PWD/.cache/cargo"
export CARGO_TARGET_DIR="$PWD/target/manglish"
export LIBCLANG_PATH=/Library/Developer/CommandLineTools/usr/lib
export CARGO_BUILD_JOBS=4
cargo build --workspace --offline --locked --release
```

The converter verifies both input hashes and refuses overwrite. It uses the pinned base's GGML header, mel filters, vocabulary and tensor layout. All 479 learned tensors come from the fine-tune. All 50,257 stored vocabulary entries matched the downloaded tokenizer bytewise. Model card declares Apache-2.0. Base notices and redistribution review remain open. Only the converted file and built executable are needed for local CPU inference on this Mac with a normalized WAV. The existing target/cpu build predates this model.

Run from the project root to create a new private diagnostic export. Choose a fresh filename each time.

```sh
set -C
umask 077
target/manglish/release/vartha-asr --model small-manglish --model-path models/weights/ggml-small-manglish.bin --audio private/phase-01/single-audio/sample-001-16k-mono.wav --backend cpu --threads 4 --language ml --timing windows > private/mixed-review.json 2> private/mixed-review.log
```

## Observations

[All 18 trials](../evidence/phase-01/manglish.json) used local CPU, greedy best of one, no translation, no prompt or context carry, temperature zero and no fallback. Each used a fresh Python parent and one Rust child. Process wall includes verification and loading. RSS is macOS getrusage child peak bytes. Each harness ran under macOS sandbox-exec with network denied to the process tree. A loopback TCP check returned EPERM before and after each run. This verifies CLI inference under network denial. Installer and desktop runtime remain untested.

| Final trial | Audio s | Wall s | Peak MiB | Malayalam code points | ASCII letters | Retries |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Mixed, explicit ml | 29.85 | 9.24 | 764.0 | 249 | 50 | 1 |
| Mixed, auto | 29.85 | 13.23 | 762.0 | 252 | 50 | 1 |
| Malayalam control, ml | 42.45 | 10.67 | 747.7 | 408 | 18 | 0 |

Single exploratory runs on reused recordings. Script counts cover U+0D00–U+0D7F and ASCII letters. They cannot verify English word preservation. Automatic language sometimes returned Kannada. English-only input also produced Malayalam in both native and window tests. Keep English-only evaluation separate.

Unprefixed trials used native timestamp decoding, which overshot the mixed clip and produced invalid bytes on the Malayalam control. The model configuration favors text without timestamp tokens. Exploratory win trials used up to 18 s and short trials up to 10 s. Both still encountered incomplete UTF-8. Final trials use the current opt-in windows mode. It searches for a quiet 100 ms interval between 6 and 8 s when more than 10 s remain. It bisects malformed windows at least 4 s long and records failed bytes in retried_windows. All final output windows had valid UTF-8 and contiguous input coverage. Times describe input ranges, with possible word splits or omissions. Human review is required. No speech alignment inferred. Default native timestamp rejection is unchanged.

Raw artifacts and review.md remain ignored under private/phase-01/manglish/. The run.py, windows.py, short.py and final.py harnesses used successive builds. Historical window settings are described above. No training code or remote model code executed. Initial sandbox DNS failure was resolved by scoped download access. Nested sandbox creation failed inside the workspace sandbox, so the network-denial profile was applied from outside it. No system configuration changed.
