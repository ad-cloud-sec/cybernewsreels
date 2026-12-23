# @ad.cybernews reel style: one channel, a different theme every reel

AD, Dec 23, 2026: wants every reel as good as reel 64, each with a different theme. This file is the guide for both Claude Code and Claude chat.

## Themes

Set `theme="<name>"` in the story. Scene code stays the same, the engine redraws it.

| Theme | Look | Suits |
|---|---|---|
| cinema (NEW, waiting for AD's OK) | realistic 3D toys: brass, glass, porcelain, soft shadows, bloom, no ink lines. Use fin(), mk(), M() from shots/ada.js | AI, big tech, flagship stories |
| film | hand-painted, ink outlines, sunset light | human stories, big hooks |
| comic | pop comic, halftone dots, thick ink | scams, funny or absurd stories, Fact Check |
| noir | black and white with one red accent, rain | breaches, spies, crime |
| riso | two-ink coral and blue print on paper | big tech, privacy, policy |
| neon | glowing outlines on black | AI, hacking tools, malware |
| pixel | retro game, dithered pixels | gaming, passwords, Cyber 101 |
| storybook | oil-painted winter storybook, warm light, brush strokes, chunky type | explainers, deadlines, year-end stories, hopeful news |
| woodblock | flat inks, wood grain, indigo lines | government, nations, legends and history |

## Characters and places

**NO robed or Egyptian-looking figures, in any reel (AD, Dec 23, 2026: "I don't want the pharaoh theme everywhere as I said I want different relevant theme for each type of video we create").** That means no cloaked hero, no robed crowds, no carved glyph walls, no stone guardians, no golden-field outro. They came from one reference reel and only suited that one.

- Import from `kit2.js`, not `kit.js`. In `kit.js`, `hero`, `mask`, `guardian` and `glyph` are the retired robed set, kept only so old reels still build. Do not import `dawnField` from bank.js.
- Call `outfit({...})` once at the top of the shots file to dress the lead character for the story: `cloth`, `legs`, `style` (short, curly, long, bun, bald), `hat` (cap, beanie), `hood`, `pack`, `bag`, `scarf`, `badge`, `skirt`.
- `person()` gives varied modern bystanders, `thief()` a striped-jumper burglar.
- Write an `outro()` shot in the story's own world. Keep the space behind the end card text plain.
- Worked examples: `shots/iphone.js`, `shots/postal.js`, `shots/kansas.js`.

## Rules

1. Theme differs from the last 4 reels. Log it: `Theme: <name>` under the reel in LOG.md.
2. New shots for every story. The theme alone is not enough.
3. One metaphor per beat (locked gate, empty chair, abandoned chip), a cut every 2 to 4 s, camera always moving.
4. Text: hook headline, at most 2 more overlays, captions. Nothing else.
5. Keep key faces and props between y 620 and y 1300.
6. Dark shots are lifted automatically in comic, noir, riso, neon, pixel and woodblock. Still check the darkest shot in stills.
7. Brand frame never changes: name top left, pill top right, captions, source line, voice, outro.

8. Full colour, full worlds: a character, a lit setting with depth and something moving in every shot. blueprint was removed after AD called it too plain (Dec 23). Benchmarks: shots/agents.js and shots/winter.js.

## Commands

- Compare themes on any timeline: `python3 sample_themes.py tl/<slug>_ig.json out.jpg "2.3 7 18.3" [themes]`
- Preview one theme without editing the story: `THEME=noir python3 build.py ...`
- Themed cover: `python3 covers.py <slug> <date> <t> "KICKER" "LINE 1:w" "LINE 2:y" [--stamp FALSE]`

## Adding a theme

Add a mode to `theme()` in film.html and an entry in themes.js (fonts, colours, end card). Fonts must be open licence (all current ones are SIL OFL). Show AD a sample before first use.
