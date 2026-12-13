# Retro terminal

> Phosphor on black: monospace everything, CRT glow, ASCII structure, the computer as an honest machine.

## Philosophy
This is the aesthetic of 1970s–80s terminals, BBSs, DOS and early UNIX, plus hacker culture. The interface is text, and text is enough. Its appeal is directness and nostalgia: a fixed grid of characters, blinking cursors, and commands instead of buttons. It works best when the metaphor is real, with things that type, scroll and respond like a terminal, and not just a green font on black.

## Must
- Use monospace for everything. Lay things out on a character grid (sizes in `ch` units).
- Use one phosphor color on near-black (green, amber or white), with brighter and dimmer tints of that same color.
- Build structure from ASCII and box-drawing characters (┌─┐│└┘, ===, [ ], >).
- Show a cursor and a prompt: `>` or `$`, with a blinking block cursor.
- Make interactive elements look like commands or menu items: `[1] Projects`, `> run demo`, keyboard shortcuts.
- Use a subtle CRT treatment: text glow, faint scanlines, slight vignette.

## Must not
- No rounded cards, photos without treatment, gradients (except the scanline overlay), or proportional fonts.
- No more than one hue (plus a single warning color like red or amber for errors).
- No heavy CRT effects that hurt legibility (strong flicker, big chromatic aberration, barrel distortion of the text itself).
- Don't fake typing for long content. Type the first line or two and show the rest instantly.

## Tokens
```css
:root {
  --bg: #0a0f0a;
  --fg: #33ff66;           /* phosphor green; amber alt: #ffb000, white alt: #e8e8e8 */
  --dim: #1f9c3f;          /* about 5.4:1 on --bg, for secondary text */
  --bright: #b6ffc8;
  --warn: #ff5f56;
  --font: "IBM Plex Mono", "JetBrains Mono", ui-monospace, "Courier New", monospace;
  --step-0: 1rem; --step-1: 1.25rem; --step-2: 2rem;   /* keep the scale tiny; size jumps break the grid feel */
  --line: 1.5;
  --col: 1ch; --measure: 80ch;
  --glow: 0 0 2px currentColor, 0 0 8px rgba(51,255,102,0.35);
  --scanlines: repeating-linear-gradient(to bottom, rgba(0,0,0,0.25) 0 1px, transparent 1px 3px);
  --radius: 0;
  --motion: steps(1) 1s;   /* cursor blink */
}
```

## Layout patterns
- **Boot screen hero**: a few lines of system output (`BOOT OK`, version, date) then a prompt with the main message being "typed".
- **Menu screen**: a numbered list of options inside an ASCII box. Arrow keys or numbers select.
- **Man page**: content as NAME / SYNOPSIS / DESCRIPTION sections, for about or docs pages.
- **Split pane**: a tmux-like layout with box-drawn borders, a status bar at the bottom and panes of logs or info.

## Signature moves
- A blinking block cursor: `▋` with `animation: blink 1s steps(1) infinite`.
- Working keyboard navigation: numbers or letters trigger the menu items.
- ASCII art headings (figlet-style). Keep them small and decorative.
- A status line at the bottom: `[NORMAL]  ~/projects  12:04`.

## Search queries
- `retro terminal website design <subject>`
- `crt terminal ui web portfolio`
- `ascii art website inspiration`
- Galleries: hoverstat.es, codepen.io (search: crt terminal), r/unixporn (for real terminal colors), cool-retro-term screenshots

## Accessibility traps
- ASCII art and box drawing are read aloud as noise. Wrap them in `aria-hidden="true"` and give real headings beside them, visually hidden if needed.
- Glow and scanlines lower legibility. Keep the glow small, the scanlines at 25% or less, and remove both under `prefers-reduced-motion` / `prefers-contrast: more`.
- A typing animation hides content from slow readers and screen readers. The full text must be in the DOM from the start.
- The dim color must stay ≥ 4.5:1. Don't use it for anything essential at small sizes.
- Blinking: no more than 3 flashes per second. The cursor blink at 1s is fine; stop it under reduced motion.
