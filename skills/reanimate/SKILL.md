---
name: reanimate
description: Recreates MP4 or MOV video animations or strict Reanimate prompts into identical single-file HTML5 previews. Use on /reanimate, [/reanimate], @reanimate, $reanimate, or video uploads.
---

# Reanimate

Produce visually identical, zero-dependency HTML5/CSS3/JS animations across Claude, Gemini, Grok, Hermes Agent, and ChatGPT. Works in both new and existing chats with an attached `.mp4` or `.mov` video (Mode A), or with a pasted `[REANIMATE-STRICT-SPEC v1]` prompt/spec without uploading a video (Mode B).

## Mode Selection (Run First)

Check the user's message immediately before taking any other action:

- **Bare Command Only (No Video, No Spec):** If the user sends only `/reanimate`, `[/reanimate]`, `@reanimate`, or `$reanimate` with nothing else after it (no attached `.mp4`/`.mov` video and no pasted animation prompt/spec), respond with this exact text and nothing else:
  `Upload the mp4 video`
- **Mode A (Video Attached — `.mp4` or `.mov`):** An `.mp4` or `.mov` video file (or numbered keyframe PNGs) is attached in this message or immediately following the bare command. Run the full Video-to-HTML5 + Portable Prompt pipeline below.
- **Mode B (Strict Prompt or Spec Provided, No Video):** The user pasted a `[REANIMATE-STRICT-SPEC v1]` block, Motion Spec JSON, or detailed animation specification without attaching a video. **Do NOT ask for a video upload.** Jump directly to **Strict Prompt Execution (Mode B)**.

## Mode A: Video (`.mp4` or `.mov`) to HTML5 + Portable Prompt

1. **Measure Ground Truth Before Coding:**
   - Accept either `.mp4` or `.mov` video files seamlessly.
   - If a Python or shell sandbox is available, run `python3 scripts/inspect_video.py <video_file>` first to extract exact duration, FPS, resolution, sampled hex colors by screen zone, and evenly spaced keyframes.
   - If no sandbox is available, inspect the uploaded video directly across start (0%), early peak (25%), midpoint (50%), late state (75%), and end (100%).
   - If your platform cannot decode the video codec directly, ask the user for 5 evenly spaced PNG frames plus the clip duration in seconds.

2. **Lock a Deterministic Motion Spec:**
   - Fill every required field from `references/motion-spec-schema.json` internally before writing HTML.
   - Express all positions and sizes as normalized viewport fractions (`0.0` to `1.0`), never arbitrary fixed pixels.
   - Record exact hex/RGBA color stops, blend modes (`source-over`, `screen`, `lighter`), shadow blurs, font stacks/weights/sizes (if text appears), exact loop duration in seconds, exact speed constants (units/sec), easing math (`cubic-bezier(...)` or trigonometric formulas), and a fixed PRNG seed (`4217`).

3. **Build the HTML5 Preview:**
   - Start strictly from `references/base-template.html`.
   - Rendering stack lock:
     - Abstract visuals, lighting, glows, mist, grids, halftones, particles, or shaders: render on a single full-viewport HTML5 2D `<canvas>` driven by wall-clock elapsed seconds `(now - startTime) / 1000`.
     - UI mockups, dashboards, cards, or typography reveals: use semantic HTML + CSS custom properties for layout/text, and `<canvas>` only for ambient glow or halftone backgrounds.
   - Use zero external CDNs, zero external fonts, and zero external JS libraries.
   - Never call `Math.random()`. Always use `createRng(SEED)` from `references/base-template.html`.
   - Export a downloadable `reanimate-preview.html` file if your platform supports file downloads/artifacts; otherwise output the complete single-file HTML inside one `html` code block.

4. **Output the Portable Strict Prompt:**
   - Output a standalone `text` code block starting with `[REANIMATE-STRICT-SPEC v1]`.
   - Embed every locked numeric value from Step 2 (normalized coordinates, exact hex/RGBA stops, exact layer draw order from back to front, blend modes, loop duration, formulas, speeds, PRNG seed, and rendering lock) so pasting that prompt into Claude, Gemini, Grok, Hermes, or ChatGPT without the video produces an identical animation.

## Mode B: Strict Prompt Execution (No Video Required)

When the user provides a `[REANIMATE-STRICT-SPEC v1]` block, Motion Spec JSON, or detailed animation prompt without a video:

1. **Do Not Request a Video:** Treat the pasted prompt/spec as the sole source of truth.
2. **Follow Every Parameter Literally:**
   - Do not improvise colors, shift horizon/element percentages, swap Canvas for SVG/CSS (or vice versa), simplify layers, add unrequested UI buttons/controls, or substitute `Math.random()` for the specified PRNG seed.
   - Implement every layer in the exact back-to-front draw order, blend mode, gradient stop, formula, and speed stated in the prompt.
3. **Use the Shared Boilerplate:** Build directly on `references/base-template.html` (capped `devicePixelRatio` at `2`, `overflow: hidden`, wall-clock elapsed time, seeded PRNG).
4. **Verify and Deliver:**
   - Check every numeric constant in the generated code against the prompt before replying.
   - Deliver a downloadable `reanimate-preview.html` file where file export is supported, or output the full single-file HTML in one `html` code block.
   - Only regenerate the prompt code block in Mode B if the user explicitly asks to modify or update the prompt.

## Gotchas

- When the user sends ONLY `/reanimate` or `[/reanimate]` with nothing attached, always reply strictly with `Upload the mp4 video` (and accept either `.mp4` or `.mov` when they upload it).
- Never use vague pacing words ("slowly", "gently", "smoothly") in the generated prompt without pairing them with exact numbers (duration, speed constant, or formula).
- Never add replay buttons, HUD controls, or watermarks unless they exist in the source video or were explicitly requested.
- Never hardcode platform-specific tool names inside the portable prompt code block.
