---
name: lyric-typography
description: Creates premium, music-synchronised lyric typography videos for vertical reels and music visuals. Uses supplied audio and verified lyric timestamps, expressive kinetic type, beat-aware transitions, word-level reveals, cinematic backgrounds and export quality controls up to 120 FPS. Use when the user asks for lyric videos, typography edits, music-synced text, kinetic typography or animated song lyrics.
---

# /lyric-typography

Create a polished lyric-typography video, not a slideshow with text pasted over music. Treat typography, rhythm, negative space, pacing, and sound as one designed system.

## Non-negotiable production rules

1. **Never invent lyrics.** Preserve the user's supplied lyrics verbatim, including language, punctuation, casing and line breaks unless asked to edit them.
2. **Never pretend timing is verified.** Use user-supplied word/line timestamps or inspect the supplied audio with an available waveform/transcription workflow. Automatic speech recognition is only a draft for singing; vocals, ad-libs, melisma and instrumental gaps require human verification.
3. **Do not silently sync by evenly dividing song duration.** That produces visibly wrong karaoke timing. If exact word timing is unavailable, create a clearly labelled rough animatic or ask for timestamp confirmation.
4. **Audio is the master clock.** Build all animation events in seconds against the original audio timeline. Do not speed up, stretch, trim or re-encode the source audio unnecessarily.
5. **Design for the platform.** Default to 1080×1920, 9:16, with critical text inside a central safe region. Avoid the top UI and bottom caption/action overlays.
6. **Use 120 FPS when requested and practical.** Render at the requested frame rate; do not claim 120 FPS if the output is 30 FPS. 120 FPS improves temporal sampling, not the visual design itself. If render cost or source footage makes 120 impractical, explain and ask before reducing it.
7. **Inspect before delivery.** Render a preview/contact sheet, inspect lyric spelling, clipping, contrast, timing, transitions and final audio duration. Fix issues before handing over the final file.

## Workflow

### 1. Intake and source audit
Identify:
- audio file and exact version (studio, sped-up, slowed, remix, live);
- complete lyric text;
- target duration/section and aspect ratio;
- desired visual direction or reference;
- requested frame rate and resolution.

If the user has supplied audio but not lyrics, do not assume an unofficial lyric transcription is correct. Extract a draft only if tools are available, then ask the user to verify uncertain words. If the user has supplied lyrics but no audio, build a design preview only; do not claim music synchronisation.

### 2. Timing map
Create `timing.json` with a single audio-relative clock. Every word should have a start and end in seconds. Include a confidence field or note for uncertain boundaries. Use word-level timing for karaoke emphasis and line-level timing for broader transitions.

Schema:
```json
{
  "audio": "song.wav",
  "duration": 30.0,
  "fps": 120,
  "width": 1080,
  "height": 1920,
  "lines": [
    {
      "text": "I been waiting all night",
      "start": 1.20,
      "end": 3.10,
      "words": [
        {"text": "I", "start": 1.20, "end": 1.38},
        {"text": "been", "start": 1.39, "end": 1.66},
        {"text": "waiting", "start": 1.67, "end": 2.20},
        {"text": "all", "start": 2.21, "end": 2.46},
        {"text": "night", "start": 2.47, "end": 3.10}
      ]
    }
  ]
}
```
The values above are illustrative only, not a timing preset. Use actual measured timestamps. Keep `words` in spoken/sung order. Adjacent word boundaries may touch; do not overlap unless the vocal actually overlaps.

### 3. Art direction
Choose one coherent visual system before animating:
- **Editorial cinematic:** oversized type, restrained palette, film grain, deliberate cuts.
- **Minimal monochrome:** precise grid, high contrast, elegant tracking and whitespace.
- **Neon/night:** controlled glow, dark atmosphere, selective accent colour.
- **Dreamy/romantic:** soft gradients, blur, gentle parallax and flowing transitions.
- **Aggressive/percussive:** condensed type, hard cuts, scale punches and directional motion.

Do not combine every effect. Establish:
- one display typeface and one supporting typeface at most;
- a 2–3 colour palette;
- a consistent alignment/grid;
- a motion vocabulary (e.g. rise, mask reveal, scale hit, blur-to-sharp);
- a clear hierarchy between current lyric, previous/next lyric and ad-libs.

### 4. Motion design
- Reveal words in sync with their own timestamps, not one generic line fade.
- Give important words emphasis through scale, weight, colour or position; avoid making every word equally loud.
- Use beat accents only when beat timestamps are known or manually confirmed.
- Use easing with purpose: fast attacks for consonants/percussion, smoother releases for sustained vowels.
- Keep transitions continuous across line changes. Avoid arbitrary resets to the centre.
- Use motion blur sparingly; preserve legibility at phone size.
- Keep the active lyric readable for the full vocal phrase. Do not hide a word before it has finished being sung.
- Use punctuation and line breaks as intentional rhythm, not decoration.

### 5. Build and render
1. Validate `timing.json`: all timestamps finite, `start < end`, words fall within their parent line, and no event exceeds the audio duration.
2. Generate the animation from the timeline using the included builder.
3. Render a low-cost preview first, then render the final at the requested FPS.
4. Mux the original audio into the silent animation using FFmpeg, preserving the original audio stream when possible:
   ```bash
   ffmpeg -y -i lyric-typography.mp4 -i song.wav \
     -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 320k \
     -shortest lyric-typography-final.mp4
   ```
5. Verify final duration, frame rate, resolution and audio presence with `ffprobe`. Ensure the animation does not end before the audio section.
6. Create a contact sheet and inspect at least the opening, first lyric transition, densest lyric section, final lyric and ending hold.

## Builder

Run:
```bash
python3 "<skill-dir>/build.py" timing.json
```
The builder creates a silent MP4 and a contact sheet. Then mux the source audio as described above. The `fps` field accepts 24–120; default is 120. `hold` may extend the visual ending. `out` controls the silent render filename.

## Delivery checklist

- [ ] Lyrics match the source exactly.
- [ ] Every word boundary is verified or clearly marked provisional.
- [ ] Text is readable on a phone and inside the safe area.
- [ ] No clipping, collisions, accidental overlaps or awkward line breaks.
- [ ] Animation accents support the music rather than competing with it.
- [ ] Final MP4 has the requested FPS, resolution and original audio.
- [ ] Final file was checked with `ffprobe` and visually inspected.
- [ ] Clearly state whether timing is verified, approximate or awaiting confirmation.

## Quality bar

The result should feel art-directed: intentional type scale, strong composition, rhythmically meaningful motion, restrained effects, clean easing, and a purposeful ending. A technically rendered file is not automatically a finished edit.
