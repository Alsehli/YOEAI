# Animated Infographic

[Back to YOEAI](../README.md) · [Windows setup](SETUP.md) · [Public downloads](https://github.com/Alsehli/YOEAI/releases)

This page describes the Windows development build tested in December 2026. The December 12 app-only download predates the composition and object animation changes. No model weights are bundled with that download.

## Try a three-scene explainer

Open **Animated Infographic**, enable English narration and paste this brief.

> Create an 18-second vertical infographic in English with exactly three scenes. First, show a rooftop solar panel in sunlight. Next, show the steps Panel, Inverter, Lamp on a dark blue to cyan gradient with flowing waves. Use the process-steps icon. Speak each label in order and reveal it when it is spoken. End with a photograph of a lit desk lamp in an evening study.

Select **Create plan** to start planning and preview. Check the labels and narration before choosing **Export MP4**. The exact plan and photographs vary with the local models.

![The panel sends power to the inverter, then the bulb lights up](images/solar-flow.gif)

## How the renderer chooses an animation

For these effects, use a designed gradient, a matching built-in icon and English narration or a heading that describes the action. The renderer checks the planned scene, so a prompt alone cannot guarantee the effect.

| Scene | What to request | What moves |
| --- | --- | --- |
| Solar power | Process steps with the labels Panel, Inverter, Lamp in that order | Current travels along the wires, the inverter waveform starts and the lamp lights up |
| Water cycle | Water icon with condensation or rainfall | Vapor gathers into a cloud or drops fall from it |
| Notifications | Smartphone icon and a request to silence alerts | The ringing bell settles and a mute mark appears |
| Task progress | Laptop icon and a focus task or download | The bar and ring fill before a check mark appears |
| Health | Heart icon with a pulse or heartbeat | The heart beats and a trace moves across it |
| Battery | Battery icon with charging or draining | The cells fill or empty |

The progress and battery graphics illustrate movement. Use an editable chart for measured values. These animations use built-in vector artwork. They do not animate individual objects inside arbitrary photos or imported images.

## Composition and timing

For generated portrait photos, the renderer measures visual detail in several horizontal areas and chooses stable positions for the headline and timed captions. This can reduce overlap with busy image areas. It cannot reliably identify every face or subject. Review the preview before exporting.

Charts, characters and manually positioned elements keep their existing layout logic. When a bar chart's highlight labels match the data in order, the portrait renderer highlights the bars directly. English timing can match spoken whole numbers from 0 through 99 while retaining digits on screen.

## Export asks for another preview

If **Export video** asks for a new preview immediately after a successful render, first check whether the narration, timing, images or other scene settings actually changed. A changed project needs a new preview.

In the December 27 Windows development build, saving a project no longer invalidates the preview just because the editor writes normal narration speed as `1` instead of `1.0`. YOEAI still checks the scene data and assets before exporting. The December 12 installer predates this fix.

**Verification.** The original six-scene project reproduced the mismatch. After restoring the equivalent speed value, the export completed without regenerating the scenes. FFprobe reported 52.4 seconds for both video and audio, 3,144 frames at 60 fps, 1440 × 2560 H.264 video and 48 kHz AAC audio. The updated comparison matched the original preview for both saved representations. All 211 local infographic tests passed, including a regression test for changed speech speed and narration text.

### For desktop source maintainers

The [source patch](../patches/infographic-export-ready.patch) includes the regression test. It targets the desktop source with `Studio.current_fingerprint` in `animated_infographic.py` and the `cinema1-` fingerprint prefix. The current public repository tree does not include that module. This patch requires matching desktop source and a rebuild. It cannot update an installed executable directly.

From the matching source directory, check compatibility before applying the downloaded patch. If the first command fails, stop and compare source versions.

```sh
git apply --check infographic-export-ready.patch
git apply infographic-export-ready.patch
python -m unittest test_infographic_export_ready
```

## What was tested

Four saved projects covered solar power, the water cycle, focus habits and bakery waste. Each produced an 18-second portrait preview at 540 × 960 and 30 fps, and an H.264 master at 1440 × 2560 and 60 fps with 48 kHz AAC audio. The test machine used an RTX 3090 with NVIDIA encoding. The preview and master used matching placement and motion timing. Battery and rainfall animation were checked separately at the frame level.

The tests reused saved plans and narration. They do not measure model generation speed or guarantee the same results on other hardware.
