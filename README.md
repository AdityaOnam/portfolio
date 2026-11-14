# portfolio

Personal portfolio of **Aditya Onam** (B.Tech Mathematics & Computing, IIT Patna).

Plain HTML, CSS and JavaScript. No framework, no build step: open `index.html` and it runs.

## Run locally

```bash
python -m http.server 5520
```

Then open <http://localhost:5520>. `compare.html` shows the dark and cream themes side by side.

## Locked design (2026-11-15)

- **Colours:** Studio orange. Dark `#0a0a0a` with warm white text, or cream `#edebe6` with ink text, and one
  orange gradient `#f3812d` → `#ef4936` (sampled from the NJACK logo) on the surname, the highlighted word and
  the B.Tech tag. The sun/moon button switches dark ↔ cream.
- **Type:** Lora for the name, card titles and stats; Inter for everything else; JetBrains Mono for small labels.
- **Hero geometry:** matches byungkwanlee.github.io. One screen tall under a 57px nav, content centred
  vertically (so it rises on shorter windows), name `min(92px, 6.6vw)`, 64px pill, 42px tagline,
  940px row of five 178×113 cards, stats in Lora 32px. Checked within 1px at 1903×900, 1503×700, 1280×650.
- **Behaviour:** opening sequence (name decodes, signal lights the cards, stats count up), pause/replay,
  mono or colour tool logos, live GitHub and Codeforces data, a gentle fade for reduced motion.

## Files

| File | What it is |
|---|---|
| `index.html` | The site |
| `themes.js` | Colour themes. The page uses `O1` (dark) and `O1L` (cream); the others are kept but hidden |
| `compare.html` | Dark and cream side by side |
| `archive/` | Earlier versions: `v1` (blue gradient), `v3` (studio layout), and the script that built the locked page |

## URL options

| Option | Effect |
|---|---|
| `?t=O1` / `?t=O1L` | Open in dark / cream |
| `?icons=color` | Show the background tool logos in their brand colours |
| `?motion=on` | Play the full opening animation even when the OS asks for reduced motion |

## Live data

Fetched in the browser on every page load: the GitHub contribution calendar (via
`github-contributions-api.jogruber.de`), recent pushes and the latest Ledgerlens commit (GitHub REST API,
unauthenticated, 60 requests/hour per visitor), and Codeforces rating and history.

Not live yet: **LeetCode** (blocks browser requests) and the Ledgerlens roadmap day. Both will come from a
daily GitHub Action that writes a cached JSON file. Until then the page shows the last known values.
