# portfolio

Personal portfolio of **Aditya Onam** (B.Tech Mathematics & Computing, IIT Patna).

Plain HTML, CSS and JavaScript. No framework, no build step: open `index.html` and it runs.

## Run locally

```bash
python -m http.server 5510
```

Then open <http://localhost:5510>.

## Files

| File | What it is |
|---|---|
| `index.html` | The whole page: hero, opening sequence, live data section |
| `themes.js` | Colour themes. The page uses **M2 Midnight ink** (dark, default) and **A2 Azure mist** (light) |

## URL options

| Option | Effect |
|---|---|
| `?t=A2` / `?t=M2` | Open in the light / dark theme (the sun/moon button does the same and is remembered) |
| `?icons=color` | Show the background tool logos in their original brand colours |
| `?motion=on` | Play the full opening animation even when the OS asks for reduced motion |

Visitors with reduced motion get a gentle opacity-only fade instead of the full sequence.

## Live data

Fetched in the browser on every page load:

- GitHub contribution calendar, via `github-contributions-api.jogruber.de`
- Recent pushes and the latest Ledgerlens commit, via the GitHub REST API (unauthenticated, 60 requests/hour per visitor)
- Codeforces rating, peak and history, via the Codeforces API

Not yet live: **LeetCode** (blocks browser requests) and the Ledgerlens roadmap day. Both will come from a
daily GitHub Action that writes a cached JSON file.
