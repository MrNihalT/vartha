# Resume Vartha · HND-0059

**Continue on this Mac.** Current Mac preview is **Vartha Mixed 7**, source checkpoint `844f024`. Models, the Python environment and private controls remain local. Keep all older apps, takes and drafts.

## Paste into the next session

> Continue Vartha Phase 01 in /Users/nihalt/Documents/projects/vartha. Start with RESUME.md and AGENTS.md. Read CODEX.md, PROGRESS.md, DECISIONS.md, CHANGELOG.md and the latest HANDOFF.md entry (HND-0059 at transfer). Verify Git, preserve local changes and append a receipt. Focus on human-verified natural language switches and anonymous speaker turns. Do not record people or share audio, transcripts or model files. Stop at the Phase 01 gate.

## Verify before editing

```sh
git status --short --branch -uall
git log -3 --oneline
tail -20 HANDOFF.md
codesign --verify --strict "$HOME/Applications/Vartha Mixed 7.app"
```

## Next experiment

1. Review [results](evidence/phase-01/mac-mixed7.json), [reproduction notes](docs/mac-evaluation.md) and [user instructions](README.md). The 35.76 s cut in the private control now has a reversible join. The suffix still needs a human check. Do not clear, rerun or close someone else's take.
2. Ask for independently checked local references and anonymous turn times for authorized English, Malayalam and natural mixed speech. Compare speaker detection off and on, including missed words, rapid switches and overlap. New cuts can change ASR. Do not treat the 144.48 s repeated public test as a real discussion. No unused long FLEURS pairs remain in this cache.
3. See tools/mac/worker.py, speakers.py, seams.py and Vartha.swift. Read the [Week 1 audit](docs/week-1-review.md). The MP4 and screenshots show synthetic test data. The separate recorded.mov was explicitly cleared for publication. Keep automatic speaker grouping opt-in and reversible. Run heavy audio tests sequentially. Use new ignored destinations and never log private speech.

[Phase 01 remains blocked](evidence/phase-01/gate.md). Required 1/10, optional 0/2. No Phase 02 or further distribution, upload or push without authorisation. The real group test and under-five-minute novice setup are outstanding.
