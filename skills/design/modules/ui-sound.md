# Sound in an interface

For adding sound feedback to a web interface, on request.

## When a sound is right

- On a confirmation or an error: something the user did has a result worth marking.
- Never while typing, on hover, or on anything that happens many times a minute.
- Every sound has a visual equivalent. Nothing is said only by sound.
- There is a control to turn sound off, and its setting is remembered. Respect the system's reduced-motion and mute settings where the platform exposes them.

## Making it with Web Audio

- Use one `AudioContext` for the whole app. Create it once and reuse it. Browsers suspend it until a user gesture: call `resume()` in the handler of the first gesture.
- Shape the volume with an exponential ramp, and end the ramp at `0.001`, not at `0`. An exponential ramp cannot reach zero, and a jump to zero is heard as a click.
- A click sound is short: 5 to 15 ms of noise, through a band-pass filter between 3 and 6 kHz with a Q between 2 and 5.
- Stop and disconnect each node when its sound ends.
- Keep the level low. Interface sound sits under whatever else the user is listening to.

Check it with the sound on and with it off: the interface must work the same.

---
Adapted from the audio rules of `userinterface-wiki` (raphaelsalaja/userinterface-wiki, MIT), shortened into one page. Its other rules are covered by the guides of this pack. See `../THIRD_PARTY.md`.
