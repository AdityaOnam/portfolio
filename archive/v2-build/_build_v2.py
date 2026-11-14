# ARCHIVED (design locked 2026-11-15). This generated the locked page, now ../../index.html, from the old
# v1 page (archive/v1/index.html). It is kept for the record of every change made; it is not part of the site
# and its relative paths assume the old v2/ folder layout, so it no longer runs as-is.
"""Build v2/index.html from the v1 page (../index.html), which is left untouched.
Each replacement must match exactly once, so a drift in v1 fails loudly instead of silently."""
import pathlib, re

here = pathlib.Path(__file__).parent
s = (here.parent / "index.html").read_text(encoding="utf-8")

def rep(a, b, count=1):
    global s
    n = s.count(a)
    assert n == count, f"expected {count} match(es), found {n}: {a[:80]!r}"
    s = s.replace(a, b)

# ---------- head: title, description, share tags, theme colour, v2 palettes ----------
rep('<title>Aditya Onam</title>',
    '<title>Aditya Onam: software, agentic AI and ML research at IIT Patna</title>\n'
    '<meta name="description" content="Aditya Onam, B.Tech Mathematics and Computing at IIT Patna. Agentic AI tools, backends, retrieval at scale, systems and physics-informed ML research.">\n'
    '<meta name="theme-color" content="#0a0a0a">\n'
    '<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 32 32%27%3E%3Cdefs%3E%3ClinearGradient id=%27g%27%3E%3Cstop offset=%270%27 stop-color=%27%23f58b27%27/%3E%3Cstop offset=%27.5%27 stop-color=%27%23ef4936%27/%3E%3Cstop offset=%271%27 stop-color=%27%23f3812b%27/%3E%3C/linearGradient%3E%3C/defs%3E%3Crect width=%2732%27 height=%2732%27 rx=%278%27 fill=%27url(%23g)%27/%3E%3Ctext x=%2716%27 y=%2722%27 font-family=%27Georgia,serif%27 font-weight=%27700%27 font-size=%2715%27 text-anchor=%27middle%27 fill=%27%23fff%27%3EAO%3C/text%3E%3C/svg%3E">\n'
    '<meta name="color-scheme" content="dark light">\n'
    '<meta property="og:type" content="website">\n'
    '<meta property="og:title" content="Aditya Onam">\n'
    '<meta property="og:description" content="Software, agentic AI and ML research. B.Tech Mathematics and Computing, IIT Patna.">\n'
    '<meta name="twitter:card" content="summary">')
rep('<script src="themes.js"></script>', '<script src="themes-v2.js"></script>')

# ---------- css: accessibility, quieter surfaces, icons on cards, pause control ----------
v2css = r'''
  /* ================= v2 layer =================
     From the Vercel web-interface guidelines, the taste skill's checker and the Linear/Vercel DESIGN.md references:
     visible focus, skip link, balanced headings, one flat accent used sparingly, hairlines instead of glows,
     2px hover lift, cards as real links with real tool icons, a pause control for looping motion. */
  :focus-visible{outline:2px solid var(--acc);outline-offset:3px;border-radius:6px}
  a,button{touch-action:manipulation;-webkit-tap-highlight-color:transparent}
  .skip{position:absolute;left:12px;top:-60px;z-index:200;padding:10px 14px;border-radius:8px;background:var(--ink);color:var(--bg);font-weight:600;text-decoration:none;transition:top .15s}
  .skip:focus{top:10px}
  .sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}
  h1,h2,.tag{text-wrap:balance}
  section[id],#tracks{scroll-margin-top:72px}
  .links a{border-radius:6px}
  .links a[aria-current]{color:var(--ink)}

  /* quieter surfaces: hairlines, accent only where it means something */
  .pill{box-shadow:none;border-color:var(--line-2)}
  .hl{box-shadow:none}
  .card,.hero.seq .card.on{box-shadow:none;border:1px solid var(--line-2);background:var(--card)}
  .hero.seq .card{box-shadow:none}
  a.card{display:block;color:inherit;text-decoration:none}
  a.card:hover{transform:translateY(-2px);border-color:var(--acc);box-shadow:none}
  .card .bar{color:var(--mu);letter-spacing:.04em;font-weight:500}
  .card .bar img{width:16px;height:16px;flex:none}
  .card .bar .f{font:500 11px "JetBrains Mono",monospace;color:var(--mu)}
  .card .bar .go{margin-left:auto;color:var(--mu-2);transition:transform .15s ease-out,color .15s}
  a.card:hover .bar .go{color:var(--acc);transform:translate(2px,-2px)}
  [data-mode=dark] .card .bar img.inv{filter:invert(1)}
  .wire{background:var(--line-2)}
  .wire i{filter:none}
  .lc{box-shadow:none;border:1px solid var(--line-2)}
  .lc:hover{transform:none;box-shadow:none}
  .lc .bar{color:var(--mu)}
  .sec-sub{color:var(--mu)}

  /* stats link to their proof */
  a.stat{color:inherit;text-decoration:none;border-radius:8px;padding:2px 6px}
  a.stat span{border-bottom:1px solid transparent;transition:border-color .15s}
  a.stat:hover span{color:var(--ink);border-bottom-color:var(--acc)}

  /* pause control for everything that loops */
  .pause{all:unset;cursor:pointer;display:flex;align-items:center;gap:6px;padding:5px 10px;border:1px solid var(--line);border-radius:999px;color:var(--mu);letter-spacing:.1em}
  .pause:hover{color:var(--ink);border-color:var(--acc)}
  html.paused .glyph,html.paused .wire i,html.paused .cur,html.paused .kicker .dot,html.paused .live .dot,html.paused .foot .cue i{animation-play-state:paused}

  /* phones: one column of cards, no orphan */
  @media (max-width:900px){.tracks{grid-template-columns:1fr;max-width:420px;margin-left:auto;margin-right:auto}.stats{gap:10px 24px}}
  /* hero geometry = byungkwanlee.github.io (measured at 1903x900, 1503x700, 1280x650):
     the section is a grid one screen tall (min-height 100vh minus the 57px nav, padding 48/24/88) whose content is
     centred vertically, so the block rises on shorter windows; the name is min(92px, 6.6vw); the pill is 64px tall;
     the live line and scroll/replay/pause row sit at the bottom of the hero, out of the centring, like his cue. */
  .hero{display:grid;align-items:center;min-height:calc(100vh - 57px);min-height:calc(100svh - 57px)}
  .hero .inner{padding-top:2px;width:100%}
  h1{font-size:min(92px,6.6vw);margin-top:17px}
  .stats{margin-top:31px}
  @media (min-width:901px){.pill{height:64px;box-sizing:border-box}}
  .hero-foot{position:absolute;left:0;right:0;bottom:22px;z-index:2;display:flex;justify-content:center;align-items:center;gap:18px;flex-wrap:wrap;padding:0 24px}
  #liveRow,#foot{display:inline-flex;align-items:center;margin:0}
  #liveRow .live{margin:0;padding-top:0;border-top:0}
  #foot{gap:12px}
  @media (max-width:900px){.hero-foot{position:static;margin-top:28px}.hero{padding-bottom:40px}}
  @media (max-width:640px){
    .pill{flex-wrap:wrap;justify-content:center;gap:6px 8px;padding:10px 16px;border-radius:18px;font-size:16px;max-width:100%}
    .pill .tagc{font-size:11px;padding:4px 8px}
    .picker{display:none!important}
  }
  .pause:focus-visible,.replay:focus-visible,.picker button:focus-visible,.tg:focus-visible{outline:2px solid var(--acc);outline-offset:3px}
  .pause,.replay{min-height:36px;padding:6px 14px;box-sizing:border-box}
  .brand{padding:8px 4px;margin:-8px -4px}
  h1.static .ch{text-shadow:1px 0 color-mix(in srgb,var(--g1) 45%,transparent),-1px 0 color-mix(in srgb,var(--ink) 30%,transparent)}
'''
rep('  /* mockup-only theme picker */', v2css + '\n  /* theme picker: visible in v2 so the palettes can be compared */')
rep('.picker{display:none}',
    '.picker{position:fixed;right:16px;bottom:16px;z-index:50;background:rgba(12,12,14,.92);color:#eee;border:1px solid rgba(255,255,255,.1);border-radius:12px;padding:10px;font:12px Inter,sans-serif;display:grid;grid-template-columns:repeat(4,auto);gap:4px}\n'
    '  .picker i{width:14px!important;height:14px!important;border-radius:50%!important}')

# ---------- markup ----------
rep('<nav>\n  <div class="wrap">\n    <div class="brand">Aditya Onam <span class="p">~/main</span></div>\n'
    '    <div class="links"><a href="#">Projects</a><a href="#">Experience</a><a href="#">Research</a><a href="#">Achievements</a><a href="#">Contact</a></div>',
    '<a class="skip" href="#top">Skip to content</a>\n<header>\n<nav aria-label="Main">\n  <div class="wrap">\n'
    '    <a class="brand" href="#top" style="text-decoration:none" translate="no">Aditya Onam <span class="p">~/main</span></a>\n'
    '    <div class="links"><a href="#tracks">Work</a><a href="#live-sec">Live</a>'
    '<a href="https://github.com/AdityaOnam" rel="noopener">GitHub</a>'
    '<a href="https://www.linkedin.com/in/aditya-onam/" rel="noopener">LinkedIn</a>'
    '<a href="mailto:adityaonam23@gmail.com">Email</a></div>')
rep('      <div class="kbd"><i class="ti ti-search"></i>Search <kbd>⌘K</kbd></div>\n', '')
rep('<i class="ti ti-palette"></i>', '<i class="ti ti-palette" aria-hidden="true"></i>')
rep('<button class="kbd tg" id="mode" aria-label="Toggle light and dark"><i class="ti ti-sun"></i></button>\n    </div>\n  </div>\n</nav>',
    '<button class="kbd tg" id="mode" aria-label="Switch between light and dark"><i class="ti ti-sun" aria-hidden="true"></i></button>\n    </div>\n  </div>\n</nav>\n</header>\n<main id="top">')

# work cards: real links, real tool icons instead of step numbers, and an h2 above the h3s
cards = [
    ("01", "Agentic AI", "Ledgerlens · MediPilot", "agents/", "claude/claude-original", "", "https://github.com/AdityaOnam/ledgerlens"),
    ("02", "Backend", "FastAPI · Postgres · AWS", "backend/", "fastapi/fastapi-original", "", "https://github.com/AdityaOnam/resume_ranking_system"),
    ("03", "Retrieval", "Amazon ML · Ranker", "retrieval/", "python/python-original", "", "https://github.com/AdityaOnam/Amazon-ML-Challenge"),
    ("04", "Systems", "OnamVPN · NSS App", "systems/", "linux/linux-original", "", "https://github.com/AdityaOnam/Virtual-Private-Netwok-Prototype"),
    ("05", "Research", "PAFNet · QSSM · RAPID", "research/", "pytorch/pytorch-original", "", "https://github.com/AdityaOnam/ResearchWork"),
]
for num, title, sub, folder, icon, inv, href in cards:
    old = f'<div class="card"><div class="bar"><s></s><s></s><s></s><span>{num}</span></div><h3>{title}</h3><p>{sub}</p></div>'
    new = (f'<a class="card" href="{href}" rel="noopener"><div class="bar">'
           f'<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/{icon}.svg" width="16" height="16" alt="" class="{inv}">'
           f'<span class="f">{folder}</span><i class="ti ti-arrow-up-right go" aria-hidden="true"></i></div>'
           f'<h3>{title}</h3><p>{sub}</p></a>')
    rep(old.replace('Amazon ML · Ranker','Amazon ML · Resume Ranker'), new)
rep('<div class="tracks" id="tracks">', '<h2 class="sr-only">What I build</h2>\n    <div class="tracks" id="tracks">')

# stats link to where each number can be checked
rep('<div class="stat"><b data-v="7">7</b><span>PROJECTS</span></div>',
    '<a class="stat" href="https://github.com/AdityaOnam?tab=repositories" rel="noopener"><b data-v="7">7</b><span>PROJECTS</span></a>')
rep('<div class="stat"><b data-v="550" data-s="+">550+</b><span>TESTS WRITTEN</span></div>',
    '<a class="stat" href="https://github.com/AdityaOnam/ledgerlens/tree/main/tests" rel="noopener"><b data-v="550" data-s="+">550+</b><span>TESTS WRITTEN</span></a>')
rep('<div class="stat"><b data-v="800" data-s="+">800+</b><span>PROBLEMS SOLVED</span></div>',
    '<a class="stat" href="https://codeforces.com/profile/adityaonam" rel="noopener"><b data-v="800" data-s="+">800+</b><span>PROBLEMS SOLVED</span></a>')
rep('<div class="stat"><b data-v="335" id="st-contrib">335</b><span>CONTRIBUTIONS</span></div>',
    '<a class="stat" href="https://github.com/AdityaOnam" rel="noopener"><b data-v="335" id="st-contrib">335</b><span>CONTRIBUTIONS</span></a>')

# pause control next to replay
rep('<button class="replay" id="replay" aria-label="Replay intro"><i class="ti ti-refresh"></i>REPLAY</button>',
    '<button class="replay" id="replay" aria-label="Replay the intro"><i class="ti ti-refresh" aria-hidden="true"></i>REPLAY</button>'
    '<button class="pause" id="pause" aria-pressed="false"><i class="ti ti-player-pause" aria-hidden="true"></i><span>PAUSE MOTION</span></button>')

# live section: real heading levels, last known values instead of grey "000" placeholders
rep('<div class="sec-h">What I&rsquo;m shipping, <span class="grad">right now</span></div>',
    '<h2 class="sec-h">What I&rsquo;m shipping, <span class="grad">right now</span></h2>')
rep('<h4>Ledgerlens</h4>', '<h3 class="h4">Ledgerlens</h3>')
s = s.replace('.lc h4{', '.lc h4,.lc .h4{')
rep('<span class="skel">000</span>', '335')
rep('<div class="big" id="gh-active"><span class="skel">00</span></div>', '<div class="big" id="gh-active">9</div>')
rep('<div class="big" id="gh-best"><span class="skel">00</span></div>', '<div class="big" id="gh-best">37</div>')
rep('<span class="skel">0000</span></div><div class="lbl">RATING</div>', '1104</div><div class="lbl">RATING</div>')
rep('<span class="skel">0000</span></div><div class="lbl">PEAK</div>', '1204</div><div class="lbl">PEAK</div>')
rep('<span class="skel">loading latest commit</span>', 'github.com/AdityaOnam/ledgerlens')
rep('<li><span class="skel">loading repositories</span></li>',
    '<li><a href="https://github.com/AdityaOnam?tab=repositories" style="color:inherit">See all repositories on GitHub</a></li>')
rep('LeetCode blocks browser requests, so this number is refreshed once a day by a GitHub Action, not on page load.',
    'LeetCode blocks browser requests, so this number is refreshed once a day by a GitHub Action instead of on page load.')
rep('\n<div class="picker" id="picker"></div>', '\n</main>\n<div class="picker" id="picker" aria-label="Palettes (comparison only)"></div>')

# bottom row leaves the centred block: close .inner before it and let the old closing tag close .hero-foot
rep('    <div class="st" id="liveRow">', '  </div>\n  <div class="hero-foot">\n    <div class="st" id="liveRow">')

# ---------- script ----------
rep('  const keep = ["M2", "A2"];', '  const keep = ["O1", "O1L"];')
rep('localStorage.getItem("theme") || "M2"', 'localStorage.getItem("theme-v2") || "O1"')
rep('localStorage.setItem("theme", THEMES[i].id);', 'localStorage.setItem("theme-v2", THEMES[i].id);')
rep('`<button data-i="${i}" title="${t.name}"><i style="background:linear-gradient(90deg,${t.g.join(",")})"></i>${t.id}</button>`',
    '`<button data-i="${i}" title="${t.name}: ${t.note}"><i style="background:${t.acc}"></i>${t.name}</button>`')

# pause: stops the canvas, CSS loops, the glitch and the word rotation; remembered
rep('  /* ---------- node network canvas ---------- */',
    '''  /* ---------- pause motion (anything looping past 5 s gets a control) ---------- */
  let paused = localStorage.getItem("motion-paused") === "1";
  const pauseBtn = document.getElementById("pause");
  const setPaused = p => { paused = p; document.documentElement.classList.toggle("paused", p);
    pauseBtn.setAttribute("aria-pressed", p); pauseBtn.querySelector("span").textContent = p ? "PLAY MOTION" : "PAUSE MOTION";
    pauseBtn.querySelector("i").className = "ti " + (p ? "ti-player-play" : "ti-player-pause"); localStorage.setItem("motion-paused", p ? "1" : "0");
    if (!p && typeof draw === "function" && !calm) requestAnimationFrame(draw); };
  pauseBtn.onclick = () => setPaused(!paused);

  /* ---------- node network canvas ---------- */''')
rep('cx.globalAlpha = 1; if (!calm) requestAnimationFrame(draw);', 'cx.globalAlpha = 1; if (!calm && !paused) requestAnimationFrame(draw);')
rep('    while (alive()) {\n      const picks', '    while (alive()) {\n      if (paused) { await sleep(600); continue; }\n      const picks')
rep('      await sleep(2600); if (!alive()) return;\n', '      await sleep(2600); if (!alive()) return;\n      while (paused && alive()) await sleep(600);\n')
rep('  document.getElementById("replay").onclick = play;', '  document.getElementById("replay").onclick = play;\n  setPaused(paused);')
rep('    document.getElementById("replay").style.display = "none";\n    const fill', '    document.getElementById("replay").style.display = "none"; pauseBtn.style.display = "none";\n    const fill')

# the network/stats now read --g1; tool mark tint stays on the flat accent
out = here / "index.html"
out.write_text(s, encoding="utf-8")
print("v2 written:", out, len(s), "chars")
