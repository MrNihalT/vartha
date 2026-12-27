# Vartha for Mac · user guide

Record a conversation or open an audio file, then review and save an editable transcript in **Malayalam, English, or both**. Vartha processes audio on your Mac. The app includes its speech models and works offline.

**Current Mac preview · Vartha Mixed 7**

This is an evaluation build. Mixed-language speech can lose words or use the wrong script. Check the audio before relying on a transcript, especially for names, numbers and decisions.

[Install](#install-on-mac) · [First transcript](#make-your-first-transcript) · [മലയാളത്തിൽ](#മലയാളത്തിൽ) · [Review](#check-and-save) · [Troubleshooting](#troubleshooting)

## Install on Mac

You need an **Apple Silicon Mac** (M-series), macOS 14 or later and about **4 GB** for the app, plus room for recordings. Testing so far covers the development Mac. Intel Macs and Windows do not have a verified build.

**Already installed?** Open Finder, press **Shift–Command–G**, enter `~/Applications`, then open **Vartha Mixed 7**.

**Have the complete app bundle?** Use these steps for a trusted preview copy.

1. If you received a ZIP, double-click it to extract the app. Keep the app bundle intact.
2. In Finder, choose **Go → Home**. Open **Applications** there, or create that folder if needed.
3. Drag **Vartha Mixed 7.app** into that folder. Wait for the copy to finish, then double-click the app.
4. Confirm you see the language selector and **Open audio**. The interface may start in Malayalam. Select **English** at the top to change the interface without changing the speech language.

**Only have the GitHub source?** Check for a verified installer on [Releases](https://github.com/MrNihalT/vartha/releases). GitHub’s **Download ZIP** contains source code and omits the speech models and runtime. A complete preview bundle is required for the steps above. Developers with the provisioned environment can use the [Mac build notes](build-mac.md).

The local preview is ad-hoc signed and has not been notarized. If macOS blocks it, stop and request a verified build from the maintainer. Keep macOS security protections enabled.

## Make your first transcript

Start with a short recording you have permission to use.

| What you hear | Speech mode |
| --- | --- |
| Mostly Malayalam | Malayalam · മലയാളം |
| People switch between languages | Malayalam + English · മലയാളം + ഇംഗ്ലീഷ് |
| Mostly English | English · ഇംഗ്ലീഷ് |

For a first mixed transcript leave **Spelling** on, **Tuned Malayalam** off and **Extra review** off. The last option adds slower alternate readings for review. It does not switch the main transcript to a different mode.

### Label a group conversation

Before recording or opening a file, get everyone’s agreement and set **Speakers** to the number of people speaking (2–8). Choose **Auto** if unsure. Leave it **Off** to skip voice grouping. This optional step groups similar voices on the Mac and adds timestamps. It can change where the app splits the audio. **Speaker 1**, **Speaker 2** and so on are guesses for this take. Check each turn, especially when people interrupt each other. Numbers can change on another run. Vartha doesn’t save a voice profile.

In the **Speakers** view, replay any turn with its play button. Click its speaker number to correct it. Choose **Multiple voices** when people speak together. **Reset label** restores the original estimate. Choose **Export timestamps** to include start times. With detection off, use the **Speakers** view after processing to add labels manually. Changing the count above the recording controls applies to the next run. Save your edits before **Run again**.

### Open a recording

Choose **Open audio**, select a WAV or M4A file up to 30 minutes long, and wait for **Draft ready**. The original file stays untouched. You can do this without microphone permission.

### Record a conversation

1. Explain what will be recorded, who will see the transcript and how it will be kept. Get everyone’s agreement before checking the consent box. Include speaker grouping if enabled.
2. Select **Record** and allow microphone access if prompted. Keep the red recording panel and timer visible to everyone. The menu bar also shows **Vartha REC**. Watch for volume warnings. Hiding the app or minimizing its window stops the recording.
3. Select **Stop and transcribe** when finished, or immediately if someone joins or withdraws consent. Stop before 30 minutes.
4. Let transcription finish before closing the app. Longer recordings can take several minutes. **Cancel** stops transcription and keeps the audio open for another run.

## Check and save

1. Open **Review audio** and play the time range you want to check. Start with any section marked **Check this section**. The app flags quiet audio, automatic changes and some possible omissions. It can still miss unflagged words.
2. In mixed mode, compare the draft with **Malayalam only**, **English only** and any alternate reading. Identical or empty choices may be hidden. **Use for this section** selects that reading. **Restore original** undoes that choice. For a word joined across a cut, listen to both sides and use **Restore both readings** or **Rejoin word**. Changing the reading or speaker can split the word again.
3. Use the menu next to each time range to assign a number, mark **Multiple voices**, or remove a label. **Reset label** returns to the original guess. Switch **Timestamps** on or off for the text file.
4. Choose **Edit text** and fix individual words. Once you edit manually, one-click replacements are disabled to protect your edits. You can still copy words from Review.
5. Choose **Save text** to write a plain-text file, or **Copy** to put the transcript on the clipboard. Save before **Run again**, **Clear**, or closing the window.

**Your microphone recording is temporary.** Save text exports words only. Clear and normal close remove the temporary take and discard the working draft. A forced quit can leave temporary audio behind. Run again replaces your edits. With everyone’s agreement, choose **Save audio** after transcription or cancellation to keep a separate WAV copy. Clearing the app leaves exported copies in place. Choose a private folder for exports and check whether it syncs to cloud storage.

## മലയാളത്തിൽ

1. മുകളിൽ **മലയാളം** തിരഞ്ഞെടുത്താൽ ആപ്പിലെ നിർദേശങ്ങൾ മലയാളത്തിൽ കാണാം. സംസാരഭാഷ വേറെ തിരഞ്ഞെടുക്കാം.
2. രണ്ടു ഭാഷകളും ഇടകലർത്തി സംസാരിക്കുമ്പോൾ **മലയാളം + ഇംഗ്ലീഷ്** തിരഞ്ഞെടുക്കുക.
3. **ഓഡിയോ തുറക്കുക** വഴി ഫയൽ തിരഞ്ഞെടുക്കാം. നേരിട്ട് റെക്കോർഡ് ചെയ്യാൻ എല്ലാവരുടെയും സമ്മതം വാങ്ങിയ ശേഷം **റെക്കോർഡ് ചെയ്യുക** അമർത്തുക.
4. സംഭാഷണം കഴിഞ്ഞാൽ **നിർത്തി എഴുത്താക്കുക** അമർത്തുക. **കേട്ട് പരിശോധിക്കുക** വഴി ഓരോ ഭാഗവും കേട്ട് തിരുത്താം.
5. സംസാരിച്ചവരെ വേർതിരിക്കാൻ എല്ലാവരുടെയും സമ്മതത്തോടെ റെക്കോർഡിങ്ങിന് മുമ്പ് **സംസാരിക്കുന്നവർ** എന്നതിൽ ആളുകളുടെ എണ്ണം തിരഞ്ഞെടുക്കുക. അറിയില്ലെങ്കിൽ **സ്വയം കണ്ടെത്തുക** തിരഞ്ഞെടുക്കാം. ആപ്പ് നൽകുന്ന നമ്പറുകൾ കേട്ട് പരിശോധിക്കുക. ഓരോ ഭാഗത്തെയും നമ്പർ മാറ്റാനും **സമയം ചേർക്കുക** തിരഞ്ഞെടുക്കാനും കഴിയും.
6. ആപ്പ് അടയ്ക്കുന്നതിന് മുമ്പ് **സേവ് ചെയ്യുക** അമർത്തി എഴുത്ത് സൂക്ഷിക്കുക. റെക്കോർഡിങ് താൽക്കാലികമാണ്. എല്ലാവരുടെയും സമ്മതമുണ്ടെങ്കിൽ **ഓഡിയോ സേവ് ചെയ്യുക** വഴി ശബ്ദവും പ്രത്യേകം സൂക്ഷിക്കാം.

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

[Development setup](development.md) · [Mac experiments](mac-evaluation.md) · [Phase tracker](../PROGRESS.md) · [Acceptance gate](../evidence/phase-01/gate.md) · [Contributor handoff](../RESUME.md) · [Privacy and evidence](../evidence/README.md)

OpenAI Codex assisted with research, implementation, evaluation and documentation. Original Vartha code is available under the [MIT licence](../LICENSE). Third-party components and models retain their own terms.
