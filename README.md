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
- **Opening (byungkwanlee.github.io style):** the hero itself is the intro. Nothing shows until it starts;
  then the name rolls letter by letter through the alphabet (A → B → … → its letter), tinted while rolling,
  each letter pulsing as it locks. Pill, tagline, cards and stats follow. Afterwards the name takes a short
  TV-static burst every few seconds (orange/cyan RGB-split slices, letters flickering as katakana).
- **Terminal decryption screen (optional, `?boot=on`):** a key-exchange log (ML-KEM-768, HKDF), a ciphertext
  block that resolves into name, role, base and status, then ACCESS GRANTED and a blur-fade into the hero.
- **Behaviour:** opening sequence (name decodes, signal lights the cards, stats count up), pause/replay,
  mono or colour tool logos, live GitHub data, a gentle fade for reduced motion.

## Files

| File | What it is |
|---|---|
| `index.html` | The site |
| `themes.js` | Colour themes. The page uses `O1` (dark) and `O1L` (cream); the others are kept but unused (the comparison picker was removed) |
| `compare.html` | Dark and cream side by side |
| `archive/` | Earlier versions: `v1` (blue gradient), `v3` (studio layout), and the script that built the locked page |

## URL options

| Option | Effect |
|---|---|
| `?t=O1` / `?t=O1L` | Open in dark / cream |
| `?motion=on` | Play the full opening animation even when the OS asks for reduced motion |
| `?boot=on` | Show the terminal decryption screen before the opening |

## Sections

Hero (opening) · Live (GitHub activity, now building, recent pushes, LeetCode) · Selected work (10 projects,
Ledgerlens featured) · Experience & education · Skills & coursework · DSA (LeetCode only) · Recognition ·
Contact · footer. Sections fade in on scroll and the nav marks the one you are in.

## Live data

Fetched in the browser on every page load: the GitHub contribution calendar (via
`github-contributions-api.jogruber.de`), recent pushes and the latest Ledgerlens commit (GitHub REST API,
unauthenticated, 60 requests/hour per visitor).

**LeetCode** blocks browser requests, so its numbers (379 solved: 123 easy, 217 medium, 39 hard; topic counts;
50 Days Badge 2026) are a snapshot taken on 2 December 2026. Update them in the `#dsa` section and the
LeetCode card in `#live-sec` when they change. Codeforces has been removed: DSA is LeetCode only.
