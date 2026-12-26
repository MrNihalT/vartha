# Vartha

Record a conversation or open an audio file, then review and save an editable transcript in **Malayalam, English, or both**. Vartha processes audio on your Mac. The app includes its speech models and works offline.

**Current Mac preview · Vartha Mixed 5**

This is an evaluation build. Mixed-language speech can lose words or use the wrong script. Check the audio before relying on a transcript, especially for names, numbers and decisions.

[Install](#install-on-mac) · [First transcript](#make-your-first-transcript) · [മലയാളത്തിൽ](#മലയാളത്തിൽ) · [Review](#check-and-save) · [Troubleshooting](#troubleshooting)

## Install on Mac

You need an **Apple Silicon Mac** (M-series), macOS 14 or later and about **4 GB** for the app, plus room for recordings. Testing so far covers the development Mac. Intel Macs and Windows do not have a verified build.

**Already installed?** Open Finder, press **Shift–Command–G**, enter `~/Applications`, then open **Vartha Mixed 5**.

**Have the complete app bundle?** Use these steps for a trusted preview copy.

1. If you received a ZIP, double-click it to extract the app. Keep the app bundle intact.
2. In Finder, choose **Go → Home**. Open **Applications** there, or create that folder if needed.
3. Drag **Vartha Mixed 5.app** into that folder. Wait for the copy to finish, then double-click the app.
4. Confirm you see the language selector and **Open audio**. The interface may start in Malayalam. Select **English** at the top to change the interface without changing the speech language.

**Only have the GitHub source?** There is no public installer on [Releases](https://github.com/MrNihalT/vartha/releases) yet. GitHub’s **Download ZIP** contains source code and omits the speech models and runtime. A complete preview bundle is required for the steps above. Developers with the provisioned environment can use the [Mac build notes](docs/mac-evaluation.md).

The local preview is ad-hoc signed and has not been notarized. If macOS blocks it, stop and request a verified build from the maintainer. Keep macOS security protections enabled.

## Make your first transcript

Start with a short recording you have permission to use.

| What you hear | Speech mode |
| --- | --- |
| Mostly Malayalam | Malayalam · മലയാളം |
| People switch between languages | Malayalam + English · മലയാളം + ഇംഗ്ലീഷ് |
| Mostly English | English · ഇംഗ്ലീഷ് |

For a first mixed transcript leave **Spelling** on, **Tuned Malayalam** off and **Extra review** off. The last option adds slower alternate readings for review. It does not switch the main transcript to a different mode.

### Open a recording

Choose **Open audio**, select a WAV or M4A file up to 30 minutes long, and wait for **Draft ready**. The original file stays untouched. You can do this without microphone permission.

### Record a conversation

1. Explain what will be recorded, who will see the transcript and how it will be kept. Get everyone’s agreement before checking the consent box.
2. Select **Record** and allow microphone access if prompted. Keep the red recording indicator and timer visible to everyone.
3. Select **Stop and transcribe** when finished, or immediately if anyone withdraws consent. Stop before 30 minutes.
4. Let transcription finish before closing the app. Longer recordings can take several minutes.

## Check and save

1. Open **Review audio** and play the time range you want to check. Start with any section marked **Check this section**. The app flags quiet audio, automatic changes and some possible omissions. It can still miss unflagged words.
2. In mixed mode, compare the draft with **Malayalam only**, **English only** and any alternate reading. Identical or empty choices may be hidden. **Use for this section** changes just that time range. **Restore original** undoes that choice.
3. Return to the editor and fix individual words. Once you edit manually, one-click replacements are disabled to protect your edits. You can still copy words from Review.
4. Choose **Save text** to write a plain-text file, or **Copy** to put the transcript on the clipboard. Save before **Run again**, **Clear**, or closing the window.

**Your microphone recording is temporary.** Save text exports words only. Clear and normal close remove the temporary take and discard the working draft. A forced quit can leave temporary audio behind. Run again replaces your edits. If you need to keep the original audio, import an authorized file you already have. Choose a private folder for exports and check whether it syncs to cloud storage.

## മലയാളത്തിൽ

1. മുകളിൽ **മലയാളം** തിരഞ്ഞെടുത്താൽ ആപ്പിലെ നിർദേശങ്ങൾ മലയാളത്തിൽ കാണാം. സംസാരഭാഷ വേറെ തിരഞ്ഞെടുക്കാം.
2. രണ്ടു ഭാഷകളും ഇടകലർത്തി സംസാരിക്കുമ്പോൾ **മലയാളം + ഇംഗ്ലീഷ്** തിരഞ്ഞെടുക്കുക.
3. **ഓഡിയോ തുറക്കുക** വഴി ഫയൽ തിരഞ്ഞെടുക്കാം. നേരിട്ട് റെക്കോർഡ് ചെയ്യാൻ എല്ലാവരുടെയും സമ്മതം വാങ്ങിയ ശേഷം **റെക്കോർഡ് ചെയ്യുക** അമർത്തുക.
4. സംഭാഷണം കഴിഞ്ഞാൽ **നിർത്തി എഴുത്താക്കുക** അമർത്തുക. **കേട്ട് പരിശോധിക്കുക** വഴി ഓരോ ഭാഗവും കേട്ട് തിരുത്താം.
5. ആപ്പ് അടയ്ക്കുന്നതിന് മുമ്പ് **സേവ് ചെയ്യുക** അമർത്തുക. എഴുത്ത് മാത്രമാണ് സേവ് ചെയ്യുന്നത്. മൈക്രോഫോണിലെ റെക്കോർഡിങ് താൽക്കാലികമാണ്.

## Troubleshooting

| Problem | What to do |
| --- | --- |
| Record is disabled | Check that everyone agreed and no other take is open. Save any draft before clearing it. |
| Microphone unavailable | Check **System Settings → Privacy & Security → Microphone** and the input selected under **Sound**. |
| Missing words or wrong language | Replay the section and compare both language readings. If the entire recording is in one language, save your draft, choose that mode and select **Run again**. |
| Audio will not open | Try a shorter WAV or M4A with an audible speech track. |
| Transcription fails | Check you opened the complete app bundle. A source ZIP or a copied executable alone cannot run the recognizers. |

## Project status

Phase 00 is complete. Phase 01 remains open for speech quality, repeatable builds, licensing and platform checks. The Mac preview is available for local evaluation. Public distribution and Windows verification are pending.

[Development setup](docs/development.md) · [Mac experiments](docs/mac-evaluation.md) · [Phase tracker](PROGRESS.md) · [Acceptance gate](evidence/phase-01/gate.md) · [Contributor handoff](RESUME.md) · [Privacy and evidence](evidence/README.md)

OpenAI Codex assisted with research, implementation, evaluation and documentation. No open-source license has been granted for this project. Third-party components and models retain their own terms.
