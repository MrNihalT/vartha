# Vartha for Mac · Malayalam training trial

## Current build · Vartha Mixed 7

[User guide](mac-guide.md) · [Build from source](build-mac.md) · [Week 1 checks](week-1-review.md)

The new Speakers view shows turn numbers, audio replay and timestamps. The speaker picker defaults to Off. Auto estimates the number of voices, while 2–8 requests a known count. A wrong count can split or merge voices. If only one group is returned, pauses of at least 800 ms can separate editable sections. A broad pause rule made seven additional word errors on the long public control. It was dropped for multi-group recordings. Earlier builder and verification commands below refer to their historical revisions.

## Previous build · Vartha Mixed 6

For the current version see the [user guide](mac-guide.md). This is a local Phase 01 evaluation bundle. No public installer was listed by GitHub CLI at the 27 December check. The builder requires the existing Apple Silicon toolchain, standalone Python 3.12 environment, local models, adapted weights and spelling table. A checkout alone is insufficient. Run from the root of the provisioned Mac using a fresh build destination. The full builder copies dependencies, weights and code. Historical commands for prior names below refer to their respective revisions.

```sh
.cache/bilingual/bin/python tools/mac/build.py
codesign --verify --strict "dist/Vartha Mixed 6.app"
```

### Mixed 6 checks

The two additional local weights come from the [sherpa-onnx speaker models](https://k2-fsa.github.io/sherpa/onnx/speaker-diarization/models.html) and use the [offline Python API](https://github.com/k2-fsa/sherpa-onnx/blob/master/python-api-examples/offline-speaker-diarization.py) with the existing sherpa-onnx 2.0.4. Before building, put the following files under ignored `models/weights/speakers/`. Use the digests in [speakers.py](../tools/mac/speakers.py) for the two ONNX files. Redistribution and dependencies still need review.

- From the [segmentation archive](https://github.com/k2-fsa/sherpa-onnx/releases/download/speaker-segmentation-models/sherpa-onnx-pyannote-segmentation-3-0.tar.bz2) take model.onnx, LICENSE and README.md. Archive SHA-256 `24615ee884c897d9d2ba09bb4d30da6bb1b15e685065962db5b02e76e4996488`.
- Keep the original filename for [3D-Speaker ERes2Net](https://github.com/k2-fsa/sherpa-onnx/releases/download/speaker-recongition-models/3dspeaker_speech_eres2net_base_sv_zh-cn_3dspeaker_16k.onnx). No runtime download.

Speaker detection defaults off. The worker verifies the weights and groups voices locally per job, using automatic clustering at threshold 0.8. Turn changes can move cuts. Sections retain continuous coverage, with short or uncertain turns left unlabelled or flagged for multiple voices. The numeric labels start in order of first appearance. These estimates need human correction. A missing or mismatched model falls back to manual labels. No profile persists. No claim of speaker accuracy, cross-session consistency or reliable recognition of rapid interruptions.

Mixed mode tests an overlapping window of at most five seconds on either side only when a section starts with a Malayalam mark. A unique timed match to the stem between the same two neighbours allows the original suffix to rejoin. A Latin stem takes a hyphen and an independent vowel. The overlapping decode cannot substitute its own ending. The app keeps both originals together and includes 1.5 seconds of extra replay context on each side. Uncertain joins remain flagged. A separate filter checks sustained English text against two Malayalam-only readings, retaining the other draft. This can still drop English words. Robust gain uses median centering and the 99.9th percentile to handle an isolated peak. Only inference audio changes.

Use the offline_python function below. Keep previous bundles installed. The comparison shares loaded recognizers between the Mixed 5 and 6 workers, using the original sectioning with speakers off. The bundle check runs the actual workers separately. Its optional --edge argument takes the authorized private control on this Mac with the local readtake helper. Never commit the input, raw results or temporary files.

```sh
offline_python -m unittest discover -s tools/mac
offline_python tools/malayalam/check_mixed6.py 72 12
offline_python tools/malayalam/check_bundle6.py --public
sed '/^@main struct Launch/,$d' tools/mac/Vartha.swift > .cache/Studio6.swift
swiftc -parse-as-library -module-cache-path .cache/swift-modules .cache/Studio6.swift tools/mac/ReviewCheck.swift -o .cache/review6
.cache/review6
```

[Aggregate results](../evidence/phase-01/mac-mixed6.json) for reused FLEURS pairs 72–83 with speakers off. Initial word errors fell from 178/557 to 160/557 (31.96% to 28.73% WER), with 8 deletions in both. Three clips improved and nine were unchanged. A second run with broader gain changed only pair 76 and added one error. Final gain ignores ordinary peaks and requires a 10× outlier or median offset of at least 0.003 for an already audible section. All 36 prepared section inputs matched the initial run again and the affected pair scored 10/64 for both on rerun. The final aggregate uses that verification and the earlier full comparison. These are development regressions. All 84 eligible pairs have been used.

The 42.453-second private control changed from one stranded mark to zero, with one reversible join at 35.76 s. The four time ranges stayed identical. Standalone English and Malayalam comparison outputs matched Mixed 5 exactly on this clip. The correct spoken ending is still unverified.

The 28.44-second stress test attenuates public pair 0 to 72 PCM16 units and inserts one 32,000-unit sample. Word errors fell from 27 to 15 in 31 words. Deletions fell from 10 to 0. The constructed 144.48-second sequence uses public FLEURS pairs 0 and 1 in order A B A B A. With speakers enabled the bundle produced 13 contiguous sections, three anonymous groups and 49 edits in 189 reference words. This is repeated read speech, with no verified speaker ground truth. It cannot qualify as a real discussion.

## Previous build · Vartha Mixed 5

Mixed 5 keeps the single-language paths unchanged. In mixed mode it lifts low-amplitude sections with a varying energy envelope before the existing peak check. Constant inputs, steady noise and digital silence are excluded from amplification by level and variation tests. Variable noise can still be amplified. The extra pass costs more processing time. A new gap must agree with the joint reading, the adjacent words in a specialist reading and a shorter-window repeat. A stricter English check addresses sections partly rendered in Malayalam script. It must preserve all recognized English words in order, protect numbers and avoid overriding Malayalam supported by the joint and Malayalam readings. Changed drafts remain reversible in Review audio. An ear icon indicates sections to check, not proof of an error.

Use the offline_python function below. The public development cache is private and the collector refuses overwrites. Use --replay on existing data. The installed quiet test needs both builds on this Mac and attenuates the first public pair to a peak of 72 PCM16 units. This is an artificial stress test.

```sh
offline_python -m unittest discover -s tools/mac
offline_python tools/malayalam/collect_coverage.py 60 12 --replay
offline_python tools/malayalam/check_recovery.py 72 12
offline_python tools/malayalam/check_installed_quiet.py
```

## Previous build · Vartha Mixed 4

Open `~/Applications/Vartha Mixed 4.app`. Leave Malayalam + English, spelling on, tuned off and Extra review off. In Review audio, each section can show Malayalam only, English only and an alternate mixed draft alongside the primary text. Select Use for this section or Restore original before manually editing. After manual edits, copy words instead. Duplicate primary readings are hidden. These checks add CPU time even with Extra review off.

The mixed route looks for a sustained English span next to a quiet interval, requires support from two English recognizers, then decodes the Malayalam side separately. Isolated English terms are aligned by onset. A second path handles recurrent short switches when two mixed passes agree on most words and the primary draft lacks a neighbouring Malayalam word. The original Mixed 3 output remains available for changed sections. English and Malayalam single-language modes retain their existing recognizers.

Use the offline_python helper below. Results compare Mixed 3 and 4 using the same longer input sections and spelling table. Public constructed pairs are not a substitute for natural conversation references. The initial wider loanword rule regressed on three pairs and was rejected.

```sh
offline_python tools/malayalam/check_context_mac.py 36 12
offline_python tools/malayalam/check_context_mac.py 48 12
offline_python -m unittest discover -s tools/mac
.cache/bilingual/bin/python tools/mac/build.py
codesign --verify --strict "dist/Vartha Mixed 4.app"
```

## Previous build · Vartha Mixed 3

Open `~/Applications/Vartha Mixed 3.app`. Use Malayalam + English and keep Extra review off for the normal route. Mixed 2 could discard Malayalam when English recognizers agreed on an entire passage. Mixed 3 keeps the same cuts but checks English-containing drafts when the mixed recognizer also emitted multiple Malayalam words. A second pass adds 120 ms before and 300 ms after. The rule compares token times after accounting for padding. It can recover a stable mixed prefix or suffix beside a shared English anchor, or repair a shifted English term between matching neighbours. Two passes of the same model can both be wrong. This adds processing time.

Review audio shows the earlier reading for changed sections. Otherwise it can show the mixed model reading. Extra review optionally tries shorter sections for additional alternatives. Only explicit selection changes the draft after generation. Save edits before rerunning. Older parity checks below compare versions 1 and 2 only.

Use the offline_python function below on the provisioned Mac. Keep private drafts and model files out of Git.

```sh
offline_python -m unittest discover -s tools/mac
offline_python tools/malayalam/check_context_mac.py 24 12
offline_python tools/malayalam/switch_stress.py
.cache/bilingual/bin/python tools/mac/build.py
codesign --verify --strict "dist/Vartha Mixed 3.app"
```

## Previous build · Vartha Mixed 2

Open `~/Applications/Vartha Mixed 2.app`. The builder targets `dist/Vartha Mixed 2.app`. Use Malayalam + English, Suggest alternatives off, Spelling on and Tuned Malayalam off. The earlier Check language switches setting changed the main transcript, which regressed on the owner’s speech. Both settings now keep the original longer mixed sections and recognizer. No earlier switch-on accuracy score transfers to this build.

Enable Suggest alternatives before importing to generate a second reading per section where available. This costs additional processing. Review audio lets you choose or restore a reading. After manual edits, copy individual words instead. Save the draft before Run again, which still replaces edits. The original mixed route retains its low-volume threshold, so quiet sections can still be empty.

With the previous and current apps installed, `offline_python tools/mac/check_mixed_parity.py` compares public control audio with both workers. The local control concatenates the first Malayalam validation and English test recordings with 6,000 samples of silence. Three matching sections with identical timestamps and text, two optional alternatives. This checks preservation only. To verify edit safety run these commands from the project root.

```sh
sed '/^@main struct Launch/,$d' tools/mac/Vartha.swift > .cache/ReviewStudio.swift
swiftc -parse-as-library -module-cache-path .cache/swift-modules -target arm64-apple-macos14 .cache/ReviewStudio.swift tools/mac/ReviewCheck.swift -o .cache/check-review
.cache/check-review
```

## Earlier builds

The native evaluation build is installed at `~/Applications/Vartha Malayalam.app` on the development Mac. Open it from Finder. It bundles its Python worker, CPU recognizers and model files. The SwiftUI front end communicates with its child process over pipes. It starts no server. The separate browser lab still offers live comparison and Full phrases.

For a session transfer follow [RESUME.md](../RESUME.md). The two test groups below informed the model choice. Keep them separate from any future independent check. Do not rerun the build or training sequence just to launch the app.

## Use the app

1. Choose Malayalam for Malayalam speech, Malayalam + English for switches or English for English-only material. English uses the existing Parakeet weights.
2. Open an authorized recording or confirm consent from everyone before recording. The microphone indicator and elapsed time remain visible during capture. Stop triggers transcription. Input is limited to 30 minutes.
3. Replay, edit, copy or save plain text. Save any changes before using Run again or closing. A microphone take uses a temporary WAV removed on Clear or normal close. A forced quit can leave a temporary file. Imported originals remain untouched.
4. **Spelling** applies a learned Malayalam ending and spacing check. **Tuned Malayalam** selects the experimental acoustic decoder. The initial setting uses the original decoder with spelling enabled. Change a setting and press Run again to compare the same take.

The app is an ad-hoc signed local Apple Silicon build, about 4 GB. It is not notarized for distribution. Physical microphone capture, timed novice setup, long conversations, Windows, other Macs and redistribution rights remain unverified. Keep the app private pending dependency and model review. This Mac-only experiment does not replace the Rust product plan.

## Training and evaluation

[Google FLEURS](https://huggingface.co/datasets/google/fleurs) Malayalam training shard 0 provided 3,043 public clips. The first 1,400 were considered for the acoustic run. Length filtering left 1,377 feature files. Script, token and CTC alignment checks further reduced these to 814 training and 78 validation clips. Splitting by normalized sentence hash kept repeated readings together. The training subset contained 8,950.1 seconds of audio. The spelling model counts words and suffixes from distinct training sentences across the shard. No owner speech was used in training.

The [IndicConformer INT8 conversion](https://huggingface.co/akm9191/sherpa-onnx-indicconformer-ml-int8) remains unchanged. A separate candidate updates the 257-class output projection and bias with CTC loss and requantizes the weights. The encoder stays fixed. A first 137-clip pilot lost validation accuracy. The final recipe retains the original segmentation for correct words, uses AdamW at 0.000075 and selects the lowest validation word errors plus one fifth of character errors across six trained checkpoints. Validation used a local fbank implementation. Exported comparisons use the app's sherpa-onnx path. Training loss alone does not determine deployment.

[Raw aggregate results](../evidence/phase-01/mac-ml-v1.json) cover two separate groups of 60 distinct Malayalam test sentences, over 9 and up to 16 seconds. Excluded all sentences from training or shorter test rows. First group word edits increased from 232 to 238 over 878 words. Character edits decreased from 548 to 539. A separate group compared spelling. Lower rates are better.

| Second group | Word edits / 861 | Word error | Character edits / 7,619 |
| --- | ---: | ---: | ---: |
| Original | 213 | 24.7% | 407 |
| Trained | 213 | 24.7% | 403 |
| Original + spelling | 210 | 24.4% | 401 |
| Trained + spelling | 212 | 24.6% | 397 |

These data informed default selection. The small difference could reflect sampling variation. Read speech gives no assurance of spontaneous dialect, speaker independence or code-switch accuracy. The next comparison needs independent conversational references. Do not tune on these two test groups again.

## Reproduction on the provisioned Mac

Keep the model and cache directories ignored. See [local dependencies](live-test.md) and [baseline weights](bilingual.md). Training also used onnx 1.24.0, onnxruntime 1.32.0, kaldi-native-fbank 1.24.0, pyarrow 27.0.0 and soundfile 0.14.0. Provision [train shard 0](https://huggingface.co/api/datasets/google/fleurs/parquet/ml_in/train/0.parquet) as `private/phase-01/ml-train.parquet` and the test split as `private/phase-01/fleurs-ml_in.parquet`. Check the training SHA-256 against evidence. Run the sequence only in a fresh output tree. Never overwrite existing results or mix stale features.

```sh
offline_python() {
  /usr/bin/sandbox-exec -p '(version 1)(allow default)(deny network*)' .cache/bilingual/bin/python "$@"
}
offline_python tools/malayalam/features.py 1400
offline_python tools/malayalam/train.py ml-v1
offline_python tools/malayalam/evaluate.py ml-v1
.cache/bilingual/bin/python tools/malayalam/lexicon.py
offline_python tools/malayalam/evaluate.py ml-v1 --spell
.cache/bilingual/bin/python tools/mac/test_orthography.py
.cache/bilingual/bin/python tools/mac/build.py
codesign --verify --strict "dist/Vartha Malayalam.app"
```

The local builder expects Swift, macOS SDK, the provisioned standalone Python 3.12 interpreter and its existing environment. That revision wrote `dist/Vartha Malayalam.app`. To check a provisioned build without printing transcripts, use a consented WAV and one of ml, en or both with base or adapted.

```sh
/usr/bin/sandbox-exec -p '(version 1)(allow default)(deny network*)' "$HOME/Applications/Vartha Malayalam.app/Contents/MacOS/Vartha" --check-audio private/phase-01/sample-003/sample-003-16k-mono.wav ml base
```

The bundled worker was exercised under network denial for all three modes on the local development build. The installed copy passed strict signature verification and the default Malayalam file check. These are coverage checks. There are no approved reference scores for the three private recordings.

## Malayalam interface and repeated decoding

The earlier builder targeted `dist/Vartha Malayalam.app` with a separate app identifier. It leaves the earlier Vartha.app alone. Use the top English / മലയാളം button to change the interface independently from the speech selector. **ഓഡിയോ തുറക്കുക** opens audio. **വീണ്ടും പ്രവർത്തിപ്പിക്കുക** reruns recognition and replaces the draft after confirmation. Save edits first.

For Malayalam-only speech, the comparison switch decodes the same segment with silence before and after (0/0, 120/200 and 280/100 ms). Stop on an empty original or agreement of the first two. Otherwise choose a complete draft with minimum summed word edit distance, preferring earlier readings on ties and keeping the original over an empty result. Each reading gets the selected spelling treatment. This costs up to three decodes. The mixed and English routes remain unchanged. Scores cover the original model with spelling enabled.

A separate spacing trial on the remaining 71 eligible test sentences increased errors from 335 to 343 in 1,140 words. That function is excluded from recognition. For consensus use the [FLEURS validation split](https://huggingface.co/api/datasets/google/fleurs/parquet/ml_in/validation/0.parquet) stored as `private/phase-01/ml-validation-new.parquet`. Exclude every normalized sentence in the local training shard and test split, use distinct 3–16 second readings in file order. See [aggregate evidence](../evidence/phase-01/mac-consensus.json). Durations measure the evaluation loop including scoring, excluding model startup. These are public read-speech comparisons, with no conversational or speaker-independence claim.

Using the offline_python function above, run the following on the provisioned Mac.

```sh
offline_python tools/malayalam/spacing_eval.py
offline_python tools/malayalam/consensus_eval.py
offline_python tools/malayalam/consensus_eval.py --replicate
.cache/bilingual/bin/python -m unittest discover -s tools/mac
codesign --verify --strict "dist/Vartha Malayalam.app"
```

| Public validation | Original + spelling | Comparison + spelling | Better / worse clips |
| --- | ---: | ---: | ---: |
| First 64 | 197 / 768 | 188 / 768 | 7 / 1 |
| Remaining 59 | 240 / 839 | 233 / 839 | 8 / 2 |

The new local build defaults to comparison enabled for Malayalam. Across both groups WER fell from 27.19% to 26.20%, and character edits fell from 745 to 724 over 14,003 code points. Disable comparison for the historical baseline. No further distinct eligible rows remain in this validation file.

## Historical Vartha Mixed · mixed-language omission checks

The previous builder targeted `dist/Vartha Mixed.app`. Previous build names above describe earlier trials. Choose **മലയാളം + ഇംഗ്ലീഷ്** and leave **ഭാഷാമാറ്റം പരിശോധിക്കുക** enabled. Turn it off for the previous mixed route. **കേട്ട് പരിശോധിക്കുക** opens audio review. Each row replays the original time range. The original draft and any different joint-model reading are selectable. These are machine readings and can both miss words. Return to the editor to correct text. Review does not rewrite edits. A nonzero section with no output is flagged. Missing words inside nonempty sections cannot be detected reliably without a reference.

The mixed route uses contiguous sections of up to ten seconds and prefers low-energy gaps of at least 140 ms. It can split at sustained language changes near a pause, compares Malayalam-only runs, checks English evidence and keeps an alternate from Gama. Low-level inputs below the earlier peak cutoff are now eligible. This can amplify noise. Short cuts can still split a word. The original mixed route remains available. No acoustic retraining or external inference.

The omission benchmark uses distinct public Malayalam readings over 16 seconds and English readings over 9 seconds, both at most 25 seconds. Exclude normalized sentences appearing in shorter rows and exclude the local Malayalam training shard. Alternate language order and add 0, 120 or 250 ms silence between the readings. These full-sentence joins do not reproduce rapid switching, dialects, overlapping speakers or the owner's audio. Word edits use scripts/evaluation.py normalization and minimum cost alignment, preferring fewer insertions and deletions on ties. Word accuracy here is 1 − WER. Counts of omitted words depend on alignment.

```sh
offline_python tools/malayalam/mixed_eval.py original 0 12
offline_python tools/malayalam/mixed_eval.py coverage 0 12
offline_python tools/malayalam/mixed_eval.py original 12 12
offline_python tools/malayalam/mixed_eval.py coverage 12 12
offline_python -m unittest discover -s tools/mac
.cache/bilingual/bin/python tools/mac/build.py
codesign --verify --strict "dist/Vartha Mixed.app"
```

[Counts](../evidence/phase-01/mac-mixed.json). Development accuracy rose from 64.0% to 79.5%. On 12 separate pairs accuracy rose from 65.6% to 77.8%, deletions fell from 34 to 19, three pairs worsened by total word edits and two tied. Elapsed times include reading and scoring, exclude model initialization and overlap other work. No controlled speed claim. The 90% goal remains open.

The final long-pair check (12 pairs starting at 24) left 123 edits in 564 words, including 9 deletions, 20 insertions and 94 substitutions for both routes. The short English-first stress test reused public rows, keeping 17 pairs within 16 seconds. Two drafts changed with identical edit counts. Both routes made 95 edits in 426 words, including 26 deletions, 4 insertions and 65 substitutions. No aggregate improvement established.
