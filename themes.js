// v2 palettes: one flat accent each, no gradients, none of the usual "AI" blue/violet/cyan.
// Each dark theme has a light twin (pair); the nav's sun/moon swaps between them.
//   acc   the single accent (surname, highlighted word, focus ring, links, live marks)
//   acc2  the accent as text on the theme's own background (meets 4.5:1)
//   hlTx  text on an accent-filled box
window.THEMES = [
  // ---------- STUDIO ORANGE (default) ----------
  // Studio orange: the orange gradient sampled from the NJACK logo (#f3812d orange -> #ef4936 red-orange),
  // used the way v1 used its gradient. Solid uses take #f05436, the logo's most common pixel.
  { id: "O1", pair: "O1L", name: "Studio orange", mode: "dark", note: "near-black, warm white, NJACK logo gradient",
    g: ["#f3812d", "#ef4936"], acc: "#f05436", acc2: "#f26a3c", hlTx: "#ffffff", bg: "#0a0a0a", ink: "#f1f0ec", mu: "#a3a29d", mu2: "#6e6d68", tint: "241,240,236" },
  { id: "O1L", pair: "O1", name: "Studio orange cream", mode: "light", note: "cream, ink black, NJACK logo gradient",
    g: ["#f3812d", "#ef4936"], acc: "#f05436", acc2: "#b8401f", hlTx: "#ffffff", bg: "#edebe6", ink: "#121211", mu: "#5d5c57", mu2: "#8d8c88", tint: "18,18,17" },

  // ---------- DARK ----------
  { id: "P1", pair: "P1L", name: "Phosphor", mode: "dark", note: "terminal amber on warm black",
    acc: "#ffb000", acc2: "#ffc23d", hlTx: "#1a1200", bg: "#0c0b09", ink: "#efe9dd", mu: "#b3aa99", mu2: "#7d7566", tint: "255,214,140" },
  { id: "S1", pair: "S1L", name: "Signal", mode: "dark", note: "international orange on graphite",
    acc: "#ff5f1f", acc2: "#ff7a45", hlTx: "#1a0700", bg: "#0e0f11", ink: "#eceef1", mu: "#a7acb4", mu2: "#727780", tint: "255,180,150" },
  { id: "G1", pair: "G1L", name: "Moss", mode: "dark", note: "sage on deep forest",
    acc: "#a6c48a", acc2: "#b6d29c", hlTx: "#101a0b", bg: "#0b0e0c", ink: "#e9ede6", mu: "#a4ad9f", mu2: "#6f786b", tint: "200,225,190" },

  // ---------- LIGHT ----------
  { id: "P1L", pair: "P1", name: "Phosphor paper", mode: "light", note: "burnt amber on warm paper",
    acc: "#c2570c", acc2: "#a3470a", hlTx: "#ffffff", bg: "#f5f1e9", ink: "#1c1a16", mu: "#5e574c", mu2: "#8a8274", tint: "120,80,20" },
  { id: "S1L", pair: "S1", name: "Signal paper", mode: "light", note: "orange on cool white",
    acc: "#e5470b", acc2: "#b93a09", hlTx: "#ffffff", bg: "#f7f7f5", ink: "#16181b", mu: "#565b63", mu2: "#878c94", tint: "40,40,50" },
  { id: "G1L", pair: "G1", name: "Moss paper", mode: "light", note: "forest green on linen",
    acc: "#3f6b3a", acc2: "#335a2f", hlTx: "#ffffff", bg: "#f3f4ef", ink: "#161a15", mu: "#545b51", mu2: "#858c81", tint: "40,70,40" },
];

window.applyTheme = function (t) {
  const s = document.documentElement.style, L = t.mode === "light";
  const set = (k, v) => s.setProperty("--" + k, v);
  document.documentElement.dataset.mode = t.mode;
  s.colorScheme = t.mode;
  const stops = t.g || [t.acc, t.acc];
  set("grad", `linear-gradient(90deg, ${stops.join(", ")})`); set("grad-v", `linear-gradient(180deg, ${stops.join(", ")})`);
  set("g1", t.acc); set("g2", stops[stops.length - 1]); set("acc", t.acc2); set("hl-tx", t.hlTx);
  set("bg", t.bg); set("ink", t.ink); set("ink-2", t.ink); set("mu", t.mu); set("mu-2", t.mu2);
  set("glow1", `rgba(${t.tint},${L ? .10 : .07})`); set("glow2", `rgba(${t.tint},${L ? .06 : .04})`); set("glow-o", "1");
  set("nav", L ? `color-mix(in srgb, ${t.bg} 82%, transparent)` : `color-mix(in srgb, ${t.bg} 72%, transparent)`);
  set("line", L ? "rgba(20,18,15,.10)" : "rgba(255,255,255,.08)");
  set("line-2", L ? "rgba(20,18,15,.18)" : "rgba(255,255,255,.14)");
  set("card", L ? "rgba(255,255,255,.65)" : "rgba(255,255,255,.025)");
  set("card-2", L ? "rgba(255,255,255,.85)" : "rgba(255,255,255,.04)");
  set("grid", L ? "rgba(20,18,15,.05)" : "rgba(255,255,255,.035)");
  const tc = document.querySelector('meta[name="theme-color"]'); if (tc) tc.content = t.bg;
};
