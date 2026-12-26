# Malayalam and English • local testing

> For the latest results jump to [Review across adjacent sections](#review-across-adjacent-sections). Earlier experiments use different inputs and protocols. See [RESUME.md](../RESUME.md) before starting another run.

Use [Vartha Test.command](../Vartha%20Test.command) on the provisioned Mac. The lab now checks **Bilingual · ML + EN** with **Second pass · Full phrases**. Select **Bilingual+ · ML + EN** on the right for the previous comparison. Gama is still available separately. For the fastest single draft, turn off Compare. Keep the old models available for testing. This remains a Phase 01 evaluation, with developer dependencies and no installer.

## What runs

The lab keeps CPU models in memory. It does not contact model providers during recognition. For the additional checkpoints below, preserve the filenames under models/weights/. The lab verifies the SHA-256 values in gama.py and bilingual.py at startup. Setup requires [the existing environment and baseline files](live-test.md). The reviewed model cards supply upstream licensing metadata. Release and derivative notices still require review.

- [Gama](https://huggingface.co/Thanushttk/gama/tree/377e3c1bc6e2aade8866f216b7647e328c111a35) in gama/indic-streaming-stt.nemo. Model card Apache-2.0. A project-specific PyTorch CPU implementation uses weights-only loading and the packaged tokenizer. It implements log mel features, 24 FastConformer layers, a Malayalam language prompt and greedy RNNT decoding. It removes language control tags. It has not been verified bit-for-bit against NeMo. The downloaded loader was inspected and never imported.
- [NVIDIA Parakeet TDT 0.6B v2, sherpa-onnx INT8](https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/tree/c71fb9dd741f3f98f5149db796c59affd29341f3) under parakeet/ with encoder, decoder and joiner .int8.onnx files and tokens.txt. CC BY 4.0.
- [Zipformer Small English](https://huggingface.co/csukuangfj/sherpa-onnx-zipformer-small-en-2023-06-26/tree/e8add5377a6cb7b629b5a0e08d6afe7a73442814) under zip-en/ with the three epoch-99-avg-1.int8.onnx files and tokens.txt. The verifier compares normalized letters with Parakeet. The similarity cutoff is an empirical rule, not a calibrated probability.

Bilingual makes one optional pause split for long inputs over six seconds. Strong English agreement favors Parakeet. Otherwise Gama proposes switch locations, with IndicConformer covering Malayalam. For short English insertions it uses time proximity and recognition agreement to replace individual Malayalam tokens. Boundaries are estimates. Short terms can be lost or assigned to a neighboring word. Foreign words, names and numbers can be transliterated. A user can compare independent drafts and score a typed reference directly on the page.

## Evaluation protocol

[Aggregate evidence](../evidence/phase-01/bilingual.json). Download the first public [FLEURS](https://huggingface.co/datasets/google/fleurs) test parquet shards (ml_in and en_us) to private/phase-01/fleurs-{language}.parquet. Development-only scoring uses pyarrow 27.0.0 and soundfile 0.14.0. Run the command below once in a fresh output location. The script refuses to replace prior scores.

```sh
/usr/bin/sandbox-exec -p '(version 1)(allow default)(deny network*)' .cache/bilingual/bin/python tools/live-test/check_languages.py 40
```

Select 2–9 second recordings in file order. The first four groups of ten per language informed development. The final group takes eligible rows 41–50 per language. Each pair concatenates one recording of each language with 250 ms silence, alternating language order. These are constructed read-speech switches with separate speakers. They do not demonstrate natural mid-sentence accuracy, Indian English performance or speaker independence. Models may have seen public data. Whole pairs go to the engines, while the live page uses smaller windows. The previous Manglish model uses its own internal windowing. Scores use scripts/evaluation.py and sum edits over total reference words or code points. No private recordings or references were used to train any model. Owner samples informed the English agreement rule and remain unscored.

## Results for the final group

Each cell gives word error rate followed by character error rate. Lower is better.

| Input | Bilingual | Gama | Other comparison |
| --- | --- | --- | --- |
| 10 constructed pairs | 30.4% / 23.4% | 46.9% / 34.8% | Manglish 46.9% / 30.2% |
| 10 Malayalam | 66.0% / 36.6% | 43.6% / 22.4% | IndicConformer 47.9% / 12.2% |
| 10 English | 6.0% / 4.9% | 16.3% / 11.4% | Parakeet 5.4% / 3.4% |

The combined mode improved these paired examples but made substantial errors on Malayalam alone. Keep the Malayalam specialist available. Routing may infer English incorrectly even in a Malayalam sentence. On the three private recordings all combined windows produced output. The English control had no Malayalam characters. The mixed clip took 8.0 seconds for 29.85 seconds of audio in a concurrent test. Timings are descriptive and exclude model loading. Compare the original speech with the private drafts before trusting any transcription.

## Bilingual+ trial • Phase 01

The owner reported lost Malayalam endings and errors at language changes. The original Bilingual decoder remains available unchanged. Bilingual+ uses the same local weights. It splits long recordings at a sustained pause before choosing a language. For consecutive runs of at least three words on either side it can also split near a quiet switch. It keeps the joint draft for longer ambiguous runs. For short insertions, matching Malayalam neighbours estimate timing drift and protect nearby words. Independent English recognition supports an insertion. Without it a term of at least three letters needs a nearby anchor and a tighter time match. This may still admit false English words. A short joint draft entirely in Malayalam can switch to English when two English models agree. Common Malayalam endings can prevent replacement by a bare English stem. A matching joint reading can restore a final chillu. The rules are incomplete, especially for names, transliterations and unfamiliar inflections. A missed insertion can stay in Malayalam or disappear.

[Aggregate evidence](../evidence/phase-01/refined.json) uses the same local FLEURS method as above. Offset 50 exposed worse paired WER without the initial pause check (22.6% original, 32.7% candidate). Offset 60 tested the restored pause check before the final neighbour fix (29.5% original, 24.7% candidate). Each offset has different speech. Only compare modes within a row.

Intermediate version on eligible recordings 71–80 per language, WER / CER

| Input | Bilingual | Bilingual+ |
| --- | --- | --- |
| 10 Malayalam | 57.6% / 26.3% | 40.2% / 13.6% |
| 10 English | 8.5% / 4.8% | 9.1% / 4.8% |
| 10 constructed pairs | 30.5% / 17.3% | 25.0% / 12.6% |

English incurred one extra word edit in 164 reference words. The last two normalized Unicode code points matched in 9 vs 10 Malayalam clips. This proxy covers clip endings only. The two reference words either side of the join occurred together in 6/10 pairs for both modes. Exact switch improvement remains unproven. Human references are still needed for conversational switches. No production selection.

The intermediate run incorrectly switched the start of the private English control into Malayalam. After revising short-phrase agreement and compound handling, the final check used eligible recordings 81–90. These are separate from earlier groups.

| Input | Bilingual WER / CER | Bilingual+ WER / CER |
| --- | --- | --- |
| 10 Malayalam | 48.0% / 21.4% | 47.1% / 21.2% |
| 10 English | 8.8% / 4.6% | 8.8% / 4.6% |
| 10 constructed pairs | 29.3% / 19.6% | 26.7% / 16.3% |

Bilingual+ made 73 word edits versus 80 in 273 paired reference words. Both matched the last two code points on 10/10 Malayalam clips. Exact join matches fell from 5/10 to 4/10. Keep the original first in the lab. The private English control stayed in Latin script, and both modes produced drafts on all 20 private windows. These are script and coverage checks only. The private offline probe read the original normalized PCM using five-second settings. Browser audio decoding can produce slightly different samples.

Run locally with the prepared environment. check_refined.py uses exclusive output creation under private/phase-01, so use an unused offset for fresh checks or archive the previous result privately first.

```sh
/usr/bin/sandbox-exec -p '(version 1)(allow default)(deny network*)' .cache/bilingual/bin/python tools/live-test/test_refined.py
/usr/bin/sandbox-exec -p '(version 1)(allow default)(deny network*)' .cache/bilingual/bin/python tools/live-test/check_refined.py 80
```

## Audio-based second pass

The right column receives the first draft and the same audio section over loopback. It adds 125 ms of leading silence and 250 ms of trailing silence, then runs Gama, IndicConformer and Parakeet again. Sequence alignment identifies replacement spans. The joint model and matching specialist must propose the same replacement, with an exception for a matching Malayalam stem and corresponding virama and chillu forms. Explicit digits and mixed-script words are protected. The checker can miss a true switch, preserve transliterations, lose punctuation or change a name. There is no language-model rewrite or training. Verify against playback.

[Aggregate checks](../evidence/phase-01/review.json) use the FLEURS procedure above. The exploratory version at offset 90 improved three drafts. After adding chillu handling and an English-only guard, offset 100 used eligible files 101–110 per language, then reused them for ten constructed pairs. Each input went through Bilingual once before checking. Counts are per draft, with correlated audio across groups.

| Input | First WER / CER | Checked WER / CER | Better / same / worse WER |
| --- | --- | --- | --- |
| Malayalam | 50.6% / 23.0% | 48.3% / 22.5% | 2 / 8 / 0 |
| English | 9.6% / 6.5% | 8.0% / 5.1% | 2 / 8 / 0 |
| Constructed pairs | 25.4% / 16.3% | 21.7% / 15.4% | 5 / 5 / 0 |

Both readings matched the exact join on five pairs and final two code points on nine Malayalam clips. These whole-clip tests allow longer inputs than the live UI. The checker proposed no changes on any of the three private samples in browser testing, including the longer mixed rerun. No human reference for those takes. Results cannot establish conversational quality or universal safety of corrections.

Run from the provisioned Mac project root. Use a fresh offset or privately archive existing reports first because output creation is exclusive.

```sh
.cache/bilingual/bin/python tools/live-test/test_review.py
/usr/bin/sandbox-exec -p '(version 1)(allow default)(deny network*)' .cache/bilingual/bin/python tools/live-test/check_review.py 100
```

## Review across adjacent sections

The original checker above remains available as Strict. Full phrases runs after Stop. It checks the two drafts separately, then feeds the checked text and combined audio to a new review. An odd last section uses one review. A Malayalam specialist reading can also replace a similar word with the same initial three code points if a neighbour aligns and the mixed decoder disputes the original. This is a heuristic. The separately selectable alternate uses Gama for Malayalam-containing text and Parakeet for English. It is excluded from automatic scores. The first draft is unchanged.

[Development comparison](../evidence/phase-01/context.json) uses cached FLEURS eligible rows 111–120 per language and the same constructed pairing protocol but with five-second lab cuts. This comparison informed the choice to retain Strict before reviewing across a cut. It is not independent validation. WER values are comparable within each row.

| Ten examples each | Draft | Strict | Full phrases |
| --- | --- | --- | --- |
| Malayalam | 61.1% | 57.8% | 56.7% |
| English | 10.4% | 9.2% | 6.4% |
| Constructed pairs | 29.3% | 28.1% | 26.6% |

Against Strict, five drafts improved, one constructed pair worsened and 24 tied. Clip groups share audio. The browser showed two highlighted words on the private mixed sample, three with longer phrases, one on Malayalam and none on English. These counts differ from direct PCM checks because browser decoding can change samples. No correctness claim on private speech.

Reproduce with an unused offset and the provisioned environment. Intermediate hypotheses remain private. The scorer emits counts only.

```sh
/usr/bin/sandbox-exec -p '(version 1)(allow default)(deny network*)' .cache/bilingual/bin/python tools/live-test/check_context.py 120
.cache/bilingual/bin/python tools/live-test/score_context.py 120
```
