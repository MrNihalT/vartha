# Resume Vartha · HND-0051

**Use the existing working folder on this Mac.** The Mac app source, Malayalam training code, evaluation report and this handoff are local changes after `6970778`. Cloning that commit alone will miss them. Do not reset, clean, replace the checkout or rebuild over the installed app.

## Paste into the next session

> Continue Vartha Phase 01 in /Users/nihalt/Documents/projects/vartha. Read RESUME.md, AGENTS.md, CODEX.md, PROGRESS.md, DECISIONS.md, CHANGELOG.md and the latest HANDOFF.md entry (HND-0051 at transfer). Verify Git and preserve all local work, including untracked Mac and training files. Focus on conversational Malayalam accuracy in the native app while preserving English. Compare against the original decoder with Spelling on using independent references. Keep inference offline and private audio out of training. Stop at the Phase 01 gate.

## Verify before editing

```sh
cd /Users/nihalt/Documents/projects/vartha
git status --short --branch -uall
git log -2 --oneline
tail -22 HANDOFF.md
ls -ld "$HOME/Applications/Vartha Mixed 4.app" "dist/Vartha Mixed 4.app" models/weights/indic-adapted/ml-v1
.cache/bilingual/bin/python tools/mac/test_orthography.py
```

Expected at transfer: branch `main`, HEAD `6970778`, local changes present. Append a handoff receipt after checking. If paths differ, reconcile them with the latest handoff first. The installed bundle runs independently of the source checkout. Changes to source files do not automatically update it.

## Next experiment

Use [Vartha Mixed 4](docs/mac-evaluation.md) with spelling enabled, tuned and Extra review off. Preserve all prior builds and any open takes. The owner reports good individual language modes and mixed errors. Mixed 4 now offers both individual readings per section. [Public repeat](evidence/phase-01/mac-specialists.json) reduced edits from 174 to 166 in 561 words, entirely from one pair. Public pairs 0–59 already used. Need independent human wording for conversational accuracy and the 90% goal. Keep private inputs and comparisons local and out of training.

## What matters

- [Mac build and training notes](docs/mac-evaluation.md) and [aggregate evidence](evidence/phase-01/mac-ml-v1.json) explain the choice of default. Training used 814 public clips and 78 validation clips. On one test group the tuned decoder increased word errors from 232 to 238. On a separate group the original plus spelling made 210 errors in 861 words, versus 212 for tuned plus spelling. Conversational quality remains unknown.
- [Mac source](tools/mac/) contains the SwiftUI interface, Python worker, spelling layer and bundle builder. [Training tools](tools/malayalam/) contain feature extraction, CTC adaptation and evaluation. Local recordings, temporary files, models, caches and both app bundles stay outside Git.
- **Vartha Test.command** starts the separate [browser lab](docs/live-test.md). Strict and Full phrases belong to that lab. Its earlier scores used different recordings and cuts.
- [Phase 01 remains blocked](evidence/phase-01/gate.md). Phase 00 passed. Required 1/10, optional 0/2. No Phase 02, publication, Git push or distribution authorization. Keep the [remaining checks](PROGRESS.md) open.
