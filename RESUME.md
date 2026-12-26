# Resume Vartha · HND-0037

**Phase 01 remains blocked.** Phase 00 passed. Required gates passed 1/10, optional 0/2. Only Phase 01 is authorized. The implementation checkpoint is `4a541dd` on `main`. The documentation checkpoint follows it. Verify the current HEAD before editing.

## Paste into a new session

> Continue Vartha Phase 01 in /Users/nihalt/Documents/projects/vartha. Read RESUME.md, AGENTS.md, CODEX.md, PROGRESS.md, DECISIONS.md, CHANGELOG.md and the newest HANDOFF.md entry (HND-0037 at transfer). Check Git and preserve existing work. Start with natural Malayalam endings and English switches in Full phrases. Compare the same take against Strict and the original using a human reference. Keep private data local and inference offline. Development downloads are allowed. Stop at the Phase 01 gate.

## Check the workspace

```sh
cd /Users/nihalt/Documents/projects/vartha
git status --short --branch
git log -2 --oneline
tail -24 HANDOFF.md
```

The newest handoff and actual files take precedence over old session prompts. Append a receipt before changing files. Earlier instructions to repeat Phase 00, reconstruct a frozen patch, or run the English recording for the first time are superseded. The first English test is in the [paired report](docs/phase-01-pair.md).

## Run the current experiment

1. On the provisioned Mac, open **Vartha Test.command**. Use the newly opened tab. Its local URL contains a private key. Keep its Terminal open and use Control-C there when finished. A fresh checkout needs [local provisioning](docs/live-test.md) before launch.
2. Select **Bilingual · ML + EN** and **Second pass · Full phrases**. Start with Samples → Mixed, or obtain everyone’s consent before recording. Stop to trigger review across adjacent sections. Replay timestamps, then compare Suggested, Alternate and Original.
3. Type an independently checked reference into the local scoring panel. Keep the take and reference unchanged while selecting **Second pass · Strict** and pressing **Run again**. Record original and suggested scores before choosing alternatives. Check the exact words around each language switch and Malayalam endings. Never infer correctness from highlights.
4. Without a human reference, leave natural accuracy unscored. An independent next check is a fresh unused FLEURS offset after 110 using the [comparison protocol](docs/bilingual.md#review-across-adjacent-sections). Check for existing reports before choosing the offset. Do not overwrite earlier runs.

## What transfers

- [Current gate](evidence/phase-01/gate.md) and [progress](PROGRESS.md) cover the limits. Development pairs gave 29.3% word error on the first draft, 28.1% with Strict and 26.6% with Full phrases. One pair got worse against Strict. These joined recordings do not validate spontaneous code switching.
- [Speech lab](tools/live-test/) contains the loopback service, interface and decoders. Start with `app.js` for audio grouping, `review.py` for Strict and `context_review.py` for longer checks. Rust CLI window decoding is a separate baseline. No production model or installer has been selected.
- On this Mac, private drafts stay under `private/phase-01/lab-context/`. Recordings, reference text, local URLs, model weights, virtual environments and build outputs stay outside Git. A new clone will lack these files. Never upload them for review.
- [Developer checks](docs/development.md) cover the offline regression suite. The remaining gate also requires repeatability, provenance and licensing, verified acceleration, Windows and packaged offline evidence. No Phase 02, remote repair, public release or submission.
