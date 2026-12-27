# Vartha for Mac · user guide

Record a conversation or open an audio file, then review and save an editable transcript in **Malayalam, English, or both**. Vartha processes audio on your Mac. After the initial download, recording and transcription work offline.

**[Download Vartha for Mac](https://github.com/MrNihalT/vartha/releases/download/v0.1.0-preview.1/Vartha-macOS-arm64.dmg)** · v0.1.0-preview.1

This is an evaluation build. Mixed-language speech can lose words or use the wrong script. Check the audio before relying on a transcript, especially for names, numbers and decisions.

[Install](#install-on-mac) · [First transcript](#make-your-first-transcript) · [മലയാളത്തിൽ](#മലയാളത്തിൽ) · [Review](#check-and-save) · [Troubleshooting](#troubleshooting)

## Install on Mac

Use an **Apple Silicon Mac** (M-series) with **macOS 14 or later** and **8 GB of free space**. The preview is ad-hoc signed and lacks Apple notarisation. If macOS blocks it, stop and request a Developer ID signed and notarised build. Keep macOS protections enabled.

1. [Download Vartha-macOS-arm64.dmg](https://github.com/MrNihalT/vartha/releases/download/v0.1.0-preview.1/Vartha-macOS-arm64.dmg) or choose that file under **Assets** on the [release page](https://github.com/MrNihalT/vartha/releases/tag/v0.1.0-preview.1). GitHub’s **Code → Download ZIP** is the source archive.
2. Open the DMG. Drag **Vartha Preview.app** onto **Applications**, wait for the copy and eject the disk. Launch the copy in Applications.
3. Choose **Download & set up**. Leave the app open. It downloads about 3.6 GB from GitHub, PyPI and Hugging Face, including the runtime and speech models. Their [separate terms and sources](build-mac.md#github-preview) apply. Setup checks SHA-256 digests. No separate Python installation is needed.
4. When you see the language selector and **Open audio**, you can disconnect from the internet. The microphone is used only when you start a recording with consent.

![First-run download and setup screen](../media/mac-setup.png)

**Interrupted setup** — Choose **Retry setup** after checking the connection and free space. Completed library and model files are checked and reused. Downloads can take longer than five minutes on slower connections.

**Remove the preview** — Quit the app, remove Vartha Preview from Applications and remove only `~/Library/Application Support/Vartha/preview-1` in Finder to reclaim the local runtime and models. Separately saved transcripts and audio stay where you exported them.

## Make your first transcript

Start with a short recording you have permission to use.

| What you hear | Speech mode |
| --- | --- |
| Mostly Malayalam | Malayalam · മലയാളം |
| People switch between languages | Malayalam + English · മലയാളം + ഇംഗ്ലീഷ് |
| Mostly English | English · ഇംഗ്ലീഷ് |

Leave **Extra review** off for a faster first mixed transcript. Turn it on for slower alternate readings. The local Mixed 7 build also shows **Spelling** and **Tuned Malayalam**. The GitHub preview uses the base models.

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

Apple Silicon മാക്കിൽ (macOS 14 അല്ലെങ്കിൽ അതിന് ശേഷം) മുകളിലെ DMG തുറന്ന് **Vartha Preview** ആപ്ലിക്കേഷൻ **Applications** ഫോൾഡറിലേക്ക് പകർത്തുക. ആപ്പ് തുറന്ന് **മലയാളം** തിരഞ്ഞെടുത്ത ശേഷം **ഡൗൺലോഡ് ചെയ്യുക** അമർത്തുക. ആദ്യമായി ഏകദേശം 3.6 GB ഡൗൺലോഡ് ചെയ്യണം. 8 GB സ്ഥലം കരുതുക. പിന്നീട് ഇന്റർനെറ്റ് ആവശ്യമില്ല. macOS തടഞ്ഞാൽ സുരക്ഷാ ക്രമീകരണങ്ങൾ മാറ്റരുത്.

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
| Transcription fails | Save any work and quit. If a file is damaged, move only the preview-1 folder described above aside and open the app again to repeat setup. |

## Project status

Phase 00 is complete. Phase 01 remains open for speech quality, repeatable builds, licensing and platform checks. On the development Mac, a clean setup downloaded and verified 3,613,804,277 bytes of dependencies. A separate test interrupted setup and completed a retry with a partial model. We copied the app from the read-only disk image, ejected it, checked the signature and used the copied app with networking denied. The bilingual file produced three sections with both scripts and two estimated speaker groups. Single-language file checks also passed.

This covers file processing on one Mac. A second Mac, microphone recording with a real group, timed independent setup and Windows remain unverified.

[Development setup](development.md) · [Mac experiments](mac-evaluation.md) · [Phase tracker](../PROGRESS.md) · [Acceptance gate](../evidence/phase-01/gate.md) · [Contributor handoff](../RESUME.md) · [Privacy and evidence](../evidence/README.md)

OpenAI Codex assisted with research, implementation, evaluation and documentation. Original Vartha code is available under the [MIT licence](../LICENSE). Third-party components and models retain their own terms.
