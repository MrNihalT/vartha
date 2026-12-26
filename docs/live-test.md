# Vartha speech lab

For the installed offline application, use the [Mac guide](mac-evaluation.md). This page describes the separate browser interface.

> [Session transfer](../RESUME.md) · [Browser comparison](bilingual.md#review-across-adjacent-sections). A fresh launcher reads the current server code. Close older sessions only after saving any wanted private work.

Double-click **Vartha Test.command** in the project folder on this Mac. Keep its Terminal window open. The page works without internet. Close the page and press Control-C in that Terminal to shut down the local service. Reopen the launcher for a new session. Keep the page URL private because it includes the access key.

- **Microphone** requires participant consent and browser permission. Speak for several seconds and watch for results. Stop releases the microphone and processes the remaining audio. Short clips and long pauses may produce unreliable text.
- **Samples** uses the three existing normalized private WAVs. Select Mixed, English or Malayalam and press Transcribe.
- **Audio file** accepts files your browser can decode. Use WAV for consistent results. Limit each take to ten minutes and imports to 100 MB.
- **Compare** runs two decoders in sequence on identical audio. Turn it off for quicker feedback. Click a timestamp after recording to listen from there. Changing models clears the drafts but keeps the current take for Run again. Clear session discards the take and drafts. Copy places text on the system clipboard.

- **Check accuracy against your words** accepts an optional typed reference after transcription. It stays in the page. Use Malayalam script for Malayalam and Latin letters for English. Each draft is scored using normalized, lowercased word and Unicode code-point edit distance, omitting punctuation and spaces for character scoring. Scores can exceed 100% with insertions. Changing the model retains the reference for a rerun. Clear session removes it.

**Bilingual+ · ML + EN** checks Malayalam neighbours and endings around English words. Compare it with the original **Bilingual · ML + EN**, which combines Malayalam and English specialists with a mixed-language recognizer. **Gama · Mixed** runs the joint recognizer alone, which may retain borrowed words that Bilingual misses. **Parakeet · English** is for English-only speech. Compare drafts by replaying the same audio. See [bilingual checks](bilingual.md).

IndicConformer targets Malayalam. Its restricted vocabulary can lose English. Manglish targets code switching but the owner found previous drafts inaccurate. Whisper Small uses an English hint. Nothing here automatically chooses a winning transcript. Times mark input ranges. Live preview waits for six seconds initially and holds back at least one second for the next phrase. Select **Longer phrases · 8 s** to listen for a pause over a wider interval with a nine-second initial wait. Use Run again to compare timings on the same take. Changing this setting clears the drafts and keeps the audio. Models can lag behind recording. The last chunk can be shorter. There is no word alignment or speaker labeling.

The test page serves only on 127.0.0.1 with an ephemeral port, strict origin and host checks plus a random key for audio requests. No remote assets, public links or microphone activation on launch. Browser memory holds the take. The Python helper uses temporary private WAVs for Rust inference, deleted when each worker finishes normally. A running worker can finish after clearing. This developer tool depends on the local checkout and provisioned environment.

## Check a draft against the audio

Keep **Compare** on and select **Second pass · Full phrases** on the right. The left draft appears live. When recording stops, the checker reviews consecutive pairs of sections together, so a timestamp on the right can cover two on the left. This takes extra processing time. Choose **Suggested**, **Alternate** or **Original** under a section where available. Alternate is another model reading and may be worse. Original restores just that section. Copy and scoring follow the selected text. **Second pass · Strict** retains the earlier per-section check. Yellow highlights indicate proposed words. Replay from a timestamp to hear the difference before copying either column. If the evidence is weak, the second draft can be identical. The optional reference box only measures errors and never feeds the checker. Choose Bilingual+ on the right to restore the previous comparison. Run again reuses the audio.

This adds processing time. It cannot recover words outside the section, or verify facts, names or meaning. Compare the [evaluation and limits](bilingual.md) before relying on these drafts.

## Recreate the Mac development setup

Use the [Rust model setup](phase-01-manglish.md) and verified Small and Manglish files. From the repository root, prepare the local test environment once.

```sh
python3.12 -m venv .cache/bilingual
.cache/bilingual/bin/python -m pip install --only-binary=:all: sherpa-onnx==2.0.4 sherpa-onnx-core==2.0.4 numpy==2.5.5 torch==2.16.0 sentencepiece==0.2.3
```

Provision the [three additional checkpoints](bilingual.md) and place model.int8.onnx and tokens.txt from the [Malayalam INT8 conversion](https://huggingface.co/akm9191/sherpa-onnx-indicconformer-ml-int8) under models/weights/indic-ml/. Startup checks both hashes in tools/live-test/server.py. This community conversion credits AI4Bharat and another export. Review the attribution chain before redistribution. The test host used macOS arm64, Python 3.12 and Chrome. The planned desktop product remains separate.
