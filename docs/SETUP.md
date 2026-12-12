# Set up YOEAI on Windows

## Install the Windows preview

You need a Windows x64 PC with Microsoft Edge installed. The app-only ZIP is 1.53 GB. Leave room for the download, the extracted installer and the installed app. Store any model files separately. Model size and available RAM or VRAM determine which models you can run.

1. [Download the December 12 app-only installer ZIP](https://github.com/Alsehli/YOEAI/releases/download/v3.0.0-preview.20261212/YOEAI-3.0-Windows-Preview-20261212.zip).
2. Right-click the ZIP in File Explorer and choose **Extract All**.
3. In the extracted folder, run `YOEAI-Setup.exe`. Keep `YOEAI-Payload.zip` in that same folder.
4. Open **YOEAI** from the desktop shortcut.

This is an unsigned preview. To verify the ZIP before installing, run the PowerShell command below from the download folder and compare the result with the [published SHA-256 checksum](https://github.com/Alsehli/YOEAI/releases/download/v3.0.0-preview.20261212/SHA256SUMS.txt).

```powershell
Get-FileHash -Algorithm SHA256 .\YOEAI-3.0-Windows-Preview-20261212.zip
```

## Send your first message

1. Save a compatible local chat model ending in `.gguf` somewhere you can find it again.
2. In YOEAI, open **Settings** and select the GGUF file.
3. Return to **Conversation**. Click **Load model** if prompted, then send a short message such as “Explain how rain forms in three sentences.”

The installer includes the inference runtime. Model weights are a separate download or an existing file on your PC.

## Create your first infographic

1. Make sure your chat model is available. Install FFmpeg and FFprobe for video rendering. Put them on your Windows PATH or set **FFmpeg executable** and **FFprobe executable** in Animated Infographic.
2. Open **Animated Infographic** and enter a brief. For a first test, try “Create a 15-second animated infographic about how rain forms. Use three scenes and no narration.”
3. Click **Create plan** to build the scenes and render a preview. Review the preview, then click **Export video**.

| Feature | What to set up |
| --- | --- |
| Local chat and infographic planning | A compatible local GGUF text model |
| Infographic preview and export | FFmpeg and FFprobe |
| Generated images and vision | The matching image or vision model and runtime |
| Narration | A compatible local voice model and runtime |
| Games and 3D generation | The external tools required by the selected workflow |

## If setup gets stuck

- **Setup cannot find the payload.** Extract the entire ZIP first. Check that `YOEAI-Setup.exe` and `YOEAI-Payload.zip` are beside each other.
- **YOEAI asks you to choose a model.** Select an existing compatible GGUF in Settings. If it lives on a removable drive, reconnect the drive and confirm the path.
- **The model fails to load.** Check that the file is complete. Try a smaller compatible model or reduce the context setting if available memory is the issue.
- **Preview or export cannot find FFmpeg.** Check both executable paths and try again.
- **An older YOEAI window stays open.** Close the older window and relaunch from the new desktop shortcut. The December 12 preview can replace an older local service when the two builds use the same profile.

See the [December 12 release notes](https://github.com/Alsehli/YOEAI/releases/tag/v3.0.0-preview.20261212) for this build’s scope.

## Build from source

YOEAI is now one product. Use Windows x64 and Python 3.13. Install both `requirements-build.txt` and `editions/lite/source/build-requirements.txt`, then run `python tools/test_portable.py`, `python tools/check_release.py` and `python tools/check_docs.py`.

The active source remains under `editions/lite/source` for compatibility. The historical root app and old build helpers are preserved as references, not as another current edition.

Use an exact clean reviewed `candidate-*` tag with `tools/build_installer_candidates.py`. The [candidate build guide](INSTALLER-CANDIDATES.md) gives the complete commands, runtime provisioning and validation scope. Output is `YOEAI-Setup.exe`, its paired `YOEAI-Payload.zip`, provenance and hashes; the app is `YOEAI.exe`. Native inputs must match the pinned b11784 ABI and integrity manifest. Preserve notices and use existing compatible models rather than copying private profiles or duplicate weights.

Use a separate LOCALAPPDATA profile for development. Never copy production credentials, ownership records or private histories. Optional speech/image/video/Ghidra/Unity/Adobe components require separate supported configuration and are not installed by this build.

See [current and historical downloads](WINDOWS-DOWNLOADS.md). Candidate extraction, clean-PC behavior, physical devices and exact signed bytes have separate qualification gates. The UI uses local HTTP; inference uses private pipes and native libraries rather than an external model server.
