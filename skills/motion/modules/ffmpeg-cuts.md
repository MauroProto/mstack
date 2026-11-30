# Cutting and assembling video with ffmpeg

Rules that prevent failures ffmpeg does not report.

1. **Subtitles go last in the filter chain,** after every overlay. Otherwise an overlay covers them.
2. **Extract each segment, then join them with `-c copy`.** One filter graph for the whole edit encodes every segment again each time an overlay is added.
3. **Fade the audio for 30 ms at each side of every cut:** `afade=t=in:st=0:d=0.03,afade=t=out:st={dur-0.03}:d=0.03`. Without it, each cut pops.
4. **Shift an overlay to its window with `setpts=PTS-STARTPTS+T/TB`.** Otherwise the window shows the middle of the overlay's animation.
5. **Pad every cut edge by 30 to 200 ms.** Timestamps from a transcript drift by 50 to 100 ms. Use less padding for a fast edit, more for a calm one.
6. **Compute subtitle times on the final timeline,** after the cuts, not on the source.
7. **Send ffmpeg's error output to a file.** Read through a pipe, it fills the pipe's buffer at about 64 KB, and the process hangs.

## Check the file, not the preview

- `ffprobe`: the duration and the frame count match the script.
- Listen across each cut, or look at the waveform there, for a pop.
- Look at one frame on each side of every cut.

Ask before overwriting an output file, and never write over the source.

---
Adapted from the ffmpeg rules of `video-use` (browser-use/video-use, MIT), reworded. Its transcription step, which needs a paid service, and its parallel sub-agents are not included. Rule 7 is from `ascii-video` (NousResearch/hermes-agent, MIT). See `../THIRD_PARTY.md`.
