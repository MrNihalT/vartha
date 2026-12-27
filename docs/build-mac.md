# Build Vartha on Apple Silicon

Organisers can [download and install the app](mac-guide.md#install-on-mac). Developers can build either the GitHub preview or the separate local Mixed 7 research bundle.

## GitHub preview

On Apple Silicon with the Apple command line tools, Swift, a macOS SDK and Python 3, start from a clean checkout.

```sh
git clone --branch v0.1.0-preview.1 https://github.com/MrNihalT/vartha.git
cd vartha
bash tools/mac/package-preview.sh
cd dist
shasum -a 256 -c Vartha-macOS-arm64.dmg.sha256
```

The script builds an ad-hoc signed app, verifies the signature and packages the DMG. For repeat builds, move the prior preview app, image and checksum out of dist first. Code signing timestamps, volume metadata and compiler differences can change a rebuilt image’s digest.

The preview contains Vartha code and a [manifest](../tools/mac/downloads.json). After the user chooses setup, [the bootstrap](../tools/mac/setup.sh) verifies [Astral’s standalone CPython 3.12.16](https://github.com/astral-sh/python-build-standalone/releases/tag/20261215) before extraction. [Setup](../tools/mac/setup_models.py) checks the pinned [PyPI](https://pypi.org/) wheels, installs them from disk, tests the imports and checks the [models below](#2-provision-the-models). The sources include [sherpa-onnx speaker models](https://k2-fsa.github.io/sherpa/onnx/speaker-diarization/models.html). The manifest records exact URLs, sizes and SHA-256 digests checked on 27 December 2026. Each upstream project retains its own licence. Check those terms for your use. The MIT licence covers original Vartha code only.

## Local Mixed 7 research bundle

The remaining steps apply only to the full development build with the experimental decoder and spelling table. Keep this bundle local.

## 1. Prepare the environment

Use macOS 14 or later on Apple Silicon, the Apple command line tools with Swift and a relocatable CPython 3.12 interpreter. The test host used standalone CPython 3.12.16. A framework-linked interpreter may depend on files outside the bundle. Use a fresh working copy containing Mixed 7 and allow space for several GB of downloads, training features and the 4 GB app.

```sh
git clone https://github.com/MrNihalT/vartha.git
cd vartha
test -f tools/mac/requirements.txt || exit 1
xcrun swiftc --version
python3.12 -m venv .cache/bilingual
.cache/bilingual/bin/python -m pip install --only-binary=:all: -r tools/mac/requirements.txt
mkdir -p models/weights/{indic-ml,gama,parakeet,zip-en,speakers} private/phase-01
```

The clone must contain this revision. If the file check fails, the public branch predates Mixed 7. The [package list](../tools/mac/requirements.txt) pins the direct dependencies used here. Rust and the browser lab are separate experiments.

## 2. Provision the models

Download the actual binary files from these sources to the folders below, relative to `models/weights/`. Use the stated revisions where given. Check upstream terms and file hashes before use. Keep the local weights out of Git.

| Folder | Source | Files |
| --- | --- | --- |
| indic-ml | [IndicConformer Malayalam INT8, akm9191 conversion](https://huggingface.co/akm9191/sherpa-onnx-indicconformer-ml-int8) | model.int8.onnx and tokens.txt |
| gama | [Thanushttk Gama](https://huggingface.co/Thanushttk/gama/tree/377e3c1bc6e2aade8866f216b7647e328c111a35) | indic-streaming-stt.nemo |
| parakeet | [NVIDIA Parakeet, csukuangfj conversion](https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/tree/c71fb9dd741f3f98f5149db796c59affd29341f3) | encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx and tokens.txt |
| zip-en | [Zipformer, csukuangfj conversion](https://huggingface.co/csukuangfj/sherpa-onnx-zipformer-small-en-2023-06-26/tree/e8add5377a6cb7b629b5a0e08d6afe7a73442814) | encoder, decoder and joiner files ending in -epoch-99-avg-1.int8.onnx and tokens.txt |
| speakers | [Segmentation archive and 3D-Speaker download links](mac-evaluation.md#mixed-6-checks) | model.onnx, LICENSE and README.md from the archive plus 3dspeaker_speech_eres2net_base_sv_zh-cn_3dspeaker_16k.onnx |

The app verifies model digests in [indic.py](../tools/live-test/indic.py), [gama.py](../tools/live-test/gama.py), [bilingual.py](../tools/live-test/bilingual.py) and [speakers.py](../tools/mac/speakers.py). The speaker threshold and speech models carry over from Mixed 6.

## 3. Recreate the optional decoder and spelling table

This build packages both decoders even though the tuned one is off by default. Download the [Malayalam public FLEURS training shard](https://huggingface.co/api/datasets/google/fleurs/parquet/ml_in/train/0.parquet) as `private/phase-01/ml-train.parquet`. Use only the public training shard. Run from the root in a fresh output directory. The scripts protect existing output against replacement.

```sh
echo '5f012b18e0e2137e6c29bcd1e1758a7b336a7ed12205f33bc81979bbeab1c14d  private/phase-01/ml-train.parquet' | shasum -a 256 -c - || exit 1
.cache/bilingual/bin/python tools/malayalam/features.py 1400
.cache/bilingual/bin/python tools/malayalam/train.py ml-v1
.cache/bilingual/bin/python tools/malayalam/lexicon.py
```

Check for model.int8.onnx, report.json and spelling.json under `models/weights/indic-adapted/ml-v1/`. See the [training report](../evidence/phase-01/mac-ml-v1.json).

## 4. Test and package

```sh
.cache/bilingual/bin/python -m unittest discover -s tools/mac
sed '/^@main struct Launch/,$d' tools/mac/Vartha.swift > .cache/Studio7.swift
swiftc -parse-as-library -module-cache-path .cache/swift-modules .cache/Studio7.swift tools/mac/ReviewCheck.swift -o .cache/review7
.cache/review7
.cache/bilingual/bin/python tools/mac/build.py
codesign --verify --strict "dist/Vartha Mixed 7.app"
```

This generates an ad-hoc signed local preview. Check the bundle layout against this view generated from the built package. The code on the right assigns labels from the duration of each voice within a section.

![Local package inventory and speaker label function](../media/inside.png)

## 5. Verify the result

Open the complete app and select the language and number of speakers. Use an authorised WAV file with two clearly separated voices. You can do this without microphone access. Compare each speaker label against the sound and check that the exported text preserves your corrections.

![Choose two speakers](../media/choose.png)

![Review the labelled result](../media/turns.png)

If a model is missing, check filenames and digests before rebuilding. Keep the bundle intact. Do not bypass OS security prompts. The original code licence does not resolve redistribution rights for all bundled models and dependencies.
