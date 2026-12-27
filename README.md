# Vartha

**Week 1 · [Capture the conversation](https://makerfaire.in/makewithmakey/challenges/1)**

Software for macOS · Independent maker [@MrNihalT](https://github.com/MrNihalT) · City withheld for privacy

[**Download Vartha for Mac (.dmg)**](https://github.com/MrNihalT/vartha/releases/download/v0.1.0-preview.1/Vartha-macOS-arm64.dmg) · [Release notes and checksum](https://github.com/MrNihalT/vartha/releases/tag/v0.1.0-preview.1)

**Apple Silicon · macOS 14 or later.** Drag Vartha Preview to Applications, open it and select **Download & set up**. First use downloads about 3.6 GB. Allow 8 GB of free space. Transcription runs offline after setup. This preview is ad-hoc signed and has no Apple notarisation. macOS may block it.

[Watch the screen recording](media/recorded.mov) · [Guided walkthrough](media/vartha-demo.mp4) · [Install and use Vartha](docs/mac-guide.md) · [മലയാളത്തിൽ](docs/mac-guide.md#മലയാളത്തിൽ) · [Build from source](docs/build-mac.md)

## The problem

At a meetup, the person taking notes can miss a decision while trying to remember who said it. In Kerala, speakers often switch between Malayalam and English in the same sentence, which can leave gaps in the transcript. I built Vartha so an organiser can replay a turn, check the words and save a readable record on their own Mac.

## Demo

[**Watch the original screen recording**](media/recorded.mov) · MOV · 1 min 10 s · Silent · [Download the video](https://raw.githubusercontent.com/MrNihalT/vartha/main/media/recorded.mov)

[**Vartha Mixed 7 · MP4 · 1 min 10 s**](media/vartha-demo.mp4) shows the Mac app processing two synthetic English voices offline, correcting a speaker label and saving text. This silent walkthrough uses captures from an automated run. The input is 14.756 seconds long. Real participant recordings stay private.

![Vartha’s Speakers view with three turns attributed to Speaker 1, Speaker 2 and Speaker 1](media/turns.png)

The same number and colour return when the same speaker speaks again. Each row has a time range and a replay button. **Speaker 1** means the first voice group the app found in this take. It cannot identify a person by name. Review the labels before relying on them.

| Setup | Processing | Export |
| --- | --- | --- |
| ![Selecting English and two speakers before opening the recording](media/choose.png) | ![Vartha checking speakers and transcribing Workshop.wav locally](media/working.png) | ![Saved text with timestamps and speaker headings](media/saved.png) |

## How it works

```mermaid
flowchart TD
    A[Everyone agrees] --> B[Visible microphone recording]
    C[Authorised audio file] --> D[Local 16 kHz mono audio]
    B --> D
    D --> E{Group voices?}
    E -->|Auto or known count| F[Estimate anonymous speaker turns]
    E -->|Off| G[Find quiet section boundaries]
    F --> H[Transcribe each section on the Mac]
    G --> H
    H --> I[Check Malayalam and English readings]
    I --> J[Replay audio and correct speaker labels]
    J --> K[Edit words and save UTF-8 text]
    B --> L[Optional local WAV copy]
```

SwiftUI handles the window and AVFoundation handles capture, audio import and replay. The app sends audio through a local pipe to a Python worker on the same Mac. The worker uses IndicConformer for Malayalam, Parakeet and Zipformer for English, and Gama to help locate language switches. Optional speaker grouping uses sherpa-onnx with pyannote segmentation and 3D-Speaker. The worker sends back timed sections. Processing works offline after the models are in place.

[Inside the bundle](docs/build-mac.md#4-test-and-package) · This view shows the installed model folders and the code that chooses a speaker for each turn.

![Model sizes and the actual voice labelling function from the build](media/inside.png)

## Bill of materials

The **₹0 total** counts additional purchases for this software build. It assumes an existing compatible Mac with its built-in microphone. It excludes the original computer price, electricity, internet access and developer time.

| Item | Quantity | Added cost | Source |
| --- | ---: | ---: | --- |
| Apple Silicon Mac with macOS 14 or later | 1 existing | ₹0 | [Mac](https://www.apple.com/in/mac/) |
| Built-in microphone | 1 included | ₹0 | Included with the test laptop |
| Swift compiler and macOS SDK | 1 toolchain | ₹0 | [Apple Developer](https://developer.apple.com/xcode/resources/) |
| Local Python runtime and packages | 1 environment | ₹0 | [Dependencies](docs/build-mac.md) |
| Malayalam, English and mixed speech models | 4 base models | ₹0 | [Sources and filenames](docs/build-mac.md#2-provision-the-models) |
| Speaker segmentation and grouping | 2 models | ₹0 | [sherpa-onnx](https://k2-fsa.github.io/sherpa/onnx/speaker-diarization/models.html) |
| Malayalam adaptation and spelling data | 1 training shard | ₹0 | [Google FLEURS](https://huggingface.co/datasets/google/fleurs) |
| **Total additional cost** | | **₹0** | |

## Build steps

1. **Install the Mac preview.** Open the [DMG](https://github.com/MrNihalT/vartha/releases/download/v0.1.0-preview.1/Vartha-macOS-arm64.dmg), drag **Vartha Preview** to Applications and eject the disk. Open the copied app. See the [installation guide](docs/mac-guide.md#install-on-mac) or [build from source](docs/build-mac.md).
2. **Set up offline transcription.** Select [Download & set up](media/mac-setup.png). The app downloads and verifies public components. The local Mixed 7 build shown in the video also includes an experimental Malayalam decoder and spelling table that are excluded from this download.
3. **Choose the language and speakers.** Select Malayalam, English or both. In [the setup screen](media/choose.png), select the number of speakers if known. Choose Auto to estimate it or Off to skip grouping.
4. **Ask before recording.** Explain what will be kept and who can read it. Get agreement from every participant, including for speaker grouping when enabled. Check the consent box and select Record. Keep the red panel and timer visible. Stop if someone joins or withdraws consent. Alternatively open an authorised file.
5. **Stop and transcribe.** Wait for [local processing](media/working.png). In [Speakers](media/turns.png), replay each turn and select its number to correct a label. Mark overlapping speech as Multiple voices.
6. **Save a copy.** Choose Edit text to make corrections, then [Save text](media/saved.png). With permission, Save audio keeps a separate WAV. Closing or clearing discards the working draft and temporary microphone take. Saved files remain.

## Code and files

Original Vartha code is available under the [MIT licence](LICENSE). Dependencies, datasets, recordings and model weights retain their own terms. This software build has no circuit board, enclosure, wiring or CAD files. The interface and icon are defined in source.

| Part | Source |
| --- | --- |
| Mac app, consent, transcript and export | [Vartha.swift](tools/mac/Vartha.swift) · [Icon.swift](tools/mac/Icon.swift) |
| Audio sections and voice grouping | [worker.py](tools/mac/worker.py) · [speakers.py](tools/mac/speakers.py) |
| Mixed speech and word boundaries | [bilingual.py](tools/live-test/bilingual.py) · [seams.py](tools/mac/seams.py) |
| First-run setup | [Setup.swift](tools/mac/Setup.swift) · [Pinned downloads](tools/mac/downloads.json) · [Installer](tools/mac/setup_models.py) |
| Packaging and checks | [build.py](tools/mac/build.py) · [ReviewCheck.swift](tools/mac/ReviewCheck.swift) |
| Earlier Rust speech experiments | [ASR crate](crates/asr) · [CLI](tools/asr-cli) |

## Proof it works

| Check | Observed result |
| --- | --- |
| Mac v0.1.0-preview.1 | A fresh DMG copy ran with networking denied on the development Mac. The bilingual control produced three continuous sections with both scripts and two estimated voice groups. English-only and Malayalam-only checks also passed. [Test scope](docs/mac-guide.md#project-status) |
| Mixed 7 with two synthetic voices | Auto merged both voices. Choosing **2 speakers** returned **Speaker 1 → Speaker 2 → Speaker 1**. The saved UTF-8 file matched the edited text and timestamps. [Walkthrough](media/vartha-demo.mp4) |
| Mixed 6 on 12 constructed Malayalam–English pairs | 160 word edits in 557 reference words, down from 178 in Mixed 5. Both missed eight words. [Counts and limitations](evidence/phase-01/mac-mixed6.json) |
| Mixed 7 on a 144.48-second stress test | Three estimated voice groups, 13 continuous sections and 49 word edits in 189 words. The test repeats public read speech. It does not establish real meeting accuracy. [Test results](evidence/phase-01/mac-mixed7.json) |

**Week 1 validation remains open.** A consenting group still needs to record a real discussion of at least two minutes, confirm everyone could see the recording indicator and check the exported transcript against the audio. A nontechnical organiser also needs to install the app and reach recording readiness in under five minutes. [Validation checklist](docs/week-1-review.md). Private proof stays outside this repository.

## What we learned

- **A quiet passage can contain a loud click.** Using only the loudest sample hid speech. A broader gain adjustment then hurt an ordinary clip, so the app now checks for extreme peaks and a varying signal before amplifying.
- **A pause can fall inside a word.** One English stem and its Malayalam ending landed in separate sections. The worker checks both sides of a cut and keeps the original readings available for review.
- **Voice groups can merge.** Even a clean two-voice example fooled Auto. Choosing a known count helped that example. Next I would test fast interruptions, nearby voices and real Malayalam–English switches against human-checked turn times.

## Credits and AI use

I built Vartha independently. The preview downloads [standalone CPython](https://github.com/astral-sh/python-build-standalone) and [pinned packages](tools/mac/downloads.json) during setup. The app uses [SwiftUI](https://developer.apple.com/xcode/swiftui/), [AVFoundation](https://developer.apple.com/av-foundation/), [sherpa-onnx and its speaker examples](https://k2-fsa.github.io/sherpa/onnx/speaker-diarization/), [PyTorch](https://pytorch.org/), [NumPy](https://numpy.org/), [SentencePiece](https://github.com/google/sentencepiece) and [ONNX Runtime](https://onnxruntime.ai/). Thanks to AI4Bharat, the IndicConformer conversion contributors, the Gama team, NVIDIA, the Zipformer contributors, pyannote, 3D-Speaker and Google FLEURS. [Model sources and conversion credits](docs/build-mac.md#2-provision-the-models). Earlier experiments used [whisper.cpp](https://github.com/ggml-org/whisper.cpp) and [whisper-rs](https://crates.io/crates/whisper-rs).

**AI disclosure.** I used OpenAI Codex to help design the app, write and debug Swift, Python and Rust, compare speech models, run tests, prepare the walkthrough and write documentation. Vartha uses local speech models to transcribe Malayalam and English and estimate anonymous speaker groups. I used public FLEURS speech for Malayalam adaptation and testing. The walkthrough uses Mac-generated test voices. No participant audio was used for training.
