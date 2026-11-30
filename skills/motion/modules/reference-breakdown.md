# Breaking down a reference video

For "how was this video made?" and "I want one like this". The result is a sheet per shot that says what is on screen, how it was probably produced, and what you could not confirm. On request.

Every conclusion needs evidence. When you cannot tell, write "unconfirmed", give your leaning, and say what is missing. "Live action or AI, unconfirmed, leaning AI" is a correct answer. A confident guess is not.

## Get the material

1. Find the cuts: `ffmpeg -i in.mp4 -vf "select='gt(scene,0.3)',showinfo" -f null -`, then check them by eye. A dissolve has no single cut frame.
2. For each shot, export three frames: start, middle, end. For a shot you doubt, export every 0.1 s and look at them enlarged.
3. Read the container: `ffprobe` gives the frame rate, the resolution, and the metadata. A file downloaded from a platform has been re-encoded, so noise and sharpness say little. Frame rate still does.
4. Extract the audio and look at its waveform against the cut times.

## What each shot is

Choose one base source per shot.

| Source | Evidence |
|---|---|
| Live action | Sensor noise, handheld shake, a native 60 fps, camera metadata |
| Film or TV footage | A frame inside black bars, a 24 or 25 fps source, a recognizable actor or show, a channel logo or watermark |
| AI video | Photo texture with no sensor noise, repeated frames from a 24 to 30 fps conversion, a floating camera, fingers, text, or objects that deform |
| Talking avatar | A fixed frontal face where only the mouth and the head move |
| 3D render | Clean materials and stable geometry, with a background that is not frozen pixel by pixel |
| 2D animation | Stable lines and flat fills, characters animated on twos. Judged by eye only |
| Stop motion | Real materials, stepped movement, slight flicker between frames. Judged by eye only |
| Code or template render | Flat blocks, few colors, straight edges, a background frozen pixel by pixel while small parts move, gradients, particles, or wireframes |
| Screen recording | A large light interface, small dense text, a page that scrolls |
| Still image with a move | The whole frame follows one zoom or pan, and nothing inside it moves |
| Still frame | The same pixels for the whole shot |

About one frame in five repeated, on a cycle of four to six frames, means the source was 24 fps: AI, 3D, or film. It was not shot natively on a phone.

When the base is live action, look for an AI pass on top: a face edge or hairline that flickers (face swap), a mouth and jaw that do not move together (lip sync), cloth texture that crawls (outfit swap), a halo around the hair (background replaced), skin too smooth with straight lines bending near the face (beautify).

## What is on top

List the layers added in the edit, each with its time range:

- captions: per line, with position, color, outline, and how they enter;
- titles, chapter cards, labels that follow an object;
- stickers, GIFs, picture in picture;
- layers that stay across cuts: a title bar, a disclaimer, a corner mark.

Text that was filmed (a phone screen, a package, a sign) is content, not a layer.

## Real material

Separate two kinds. Pixels embedded in the frame (a photo, a screenshot, a screen recording, a clip of the user) must be supplied as original files to remake the video. A product, a logo, or a person that appears inside a generated or 3D shot is a reference image to prepare.

## Sound

- Voice: a person or synthetic speech, and the tone.
- Music: style, tempo, sections. Whether it is a stock track or generated is usually unconfirmed. Say so, and say how to check.
- Effects: the time of each one, and the event on screen that it lands on. Quiet effects are easy to miss.
- Whether the cuts land on the beat.

## The sheet

One row per shot. Do not merge shots because they were made the same way.

| # | Time | What is visible | Layers on top | How it was made (inferred, confidence) | Evidence | Material | To remake it |
|---|---|---|---|---|---|---|---|

- "What is visible" holds only what a reader can check against the frames: content, camera move, flaws.
- Measurements such as frame rate, noise, and metadata go under "Evidence".
- When the frames and the measurements disagree, write both.

Open the answer with one sentence on how the video was made. Then the sheet, the layers, the sound, the real material the user must supply, and the open questions. Give a remake plan only when asked. Group it by how the work is done: generated shots by generation call, filmed shots by location and camera setup. Ask before any step that costs money.

Footage cut from a film or a series belongs to its owner. Say so when the remake would reuse it.

---
Adapted from `rea-video` (JuneYaooo/rea-video, Apache-2.0): the method only, translated from Chinese and shortened. Its command-line tool, its sub-agents, its memory of preferences, and its closing list of recommended tools are not included, and the ffmpeg steps replace the tool's own. See `../THIRD_PARTY.md`.
