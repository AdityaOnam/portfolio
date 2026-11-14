// Families: Azure (light) + Midnight blue (dark), 4 sub-variants each; plus Monochrome (black and white), 2 pairs.
// Each light theme names its dark twin in `pair`, so the nav's sun/moon toggle swaps mode and keeps the same character.
//   g      accent gradient (surname, highlight word, packets, details)
//   acc    solid accent for small text, readable on bg
//   hlTx   text colour on the gradient highlight box
//   glow   strength of the background blooms (0..1)
window.THEMES = [
  // ---------- AZURE (light) / MIDNIGHT (dark) ----------
  { id: "A1", pair: "M1", family: "blue", name: "Azure", mode: "light", note: "the original",
    g: ["#1d4ed8", "#0ea5e9"], acc: "#1d4ed8", hlTx: "#ffffff",
    bg: "#f6f9ff", glow1: "#dbeafe", glow2: "#cffafe", glow: 1 },
  { id: "A2", pair: "M2", family: "blue", name: "Azure mist", mode: "light", note: "softer, cleaner white",
    g: ["#2563eb", "#38bdf8"], acc: "#2563eb", hlTx: "#ffffff",
    bg: "#f9fbfd", glow1: "#e3edfc", glow2: "#e4f6fd", glow: .7 },
  { id: "A3", pair: "M3", family: "blue", name: "Azure deep", mode: "light", note: "darker blue, more formal",
    g: ["#1e3a8a", "#1d4ed8", "#0284c7"], acc: "#1e40af", hlTx: "#ffffff",
    bg: "#f5f8fc", glow1: "#dbe6f8", glow2: "#dcefff", glow: .85 },
  { id: "A4", pair: "M4", family: "blue", name: "Azure paper", mode: "light", note: "neutral paper, almost no glow",
    g: ["#1d4ed8", "#0891b2"], acc: "#1d4ed8", hlTx: "#ffffff",
    bg: "#fafaf9", glow1: "#e8eef9", glow2: "#e6f3f6", glow: .45 },

  // ---------- MIDNIGHT BLUE (dark) ----------
  { id: "M1", pair: "A1", family: "blue", name: "Midnight blue", mode: "dark", note: "the original",
    g: ["#3b82f6", "#22d3ee"], acc: "#60a5fa", hlTx: "#020617",
    bg: "#050b1a", glow1: "#1e3a8a", glow2: "#155e75", glow: 1 },
  { id: "M2", pair: "A2", family: "blue", name: "Midnight ink", mode: "dark", note: "near-black, restrained",
    g: ["#3b82f6", "#22d3ee"], acc: "#60a5fa", hlTx: "#020617",
    bg: "#07090e", glow1: "#172554", glow2: "#0c3a4a", glow: .6 },
  { id: "M3", pair: "A3", family: "blue", name: "Midnight navy", mode: "dark", note: "richer navy, deeper blue",
    g: ["#2563eb", "#3b82f6", "#38bdf8"], acc: "#7aa7ff", hlTx: "#ffffff",
    bg: "#061127", glow1: "#1e3a8a", glow2: "#1e40af", glow: .9 },
  { id: "M4", pair: "A4", family: "blue", name: "Midnight cyan", mode: "dark", note: "leans cyan, cooler",
    g: ["#0ea5e9", "#67e8f9"], acc: "#67e8f9", hlTx: "#03141c",
    bg: "#04101a", glow1: "#0c4a6e", glow2: "#155e75", glow: .8 },
  // ---------- MONOCHROME ----------
  { id: "W1", pair: "K1", family: "mono", name: "Paper white", mode: "light", note: "pure white, black ink",
    g: ["#000000", "#3f3f46"], acc: "#18181b", hlTx: "#ffffff",
    bg: "#ffffff", glow1: "#f4f4f5", glow2: "#f4f4f5", glow: .5 },
  { id: "W2", pair: "K2", family: "mono", name: "Soft white", mode: "light", note: "off-white, grey gradient",
    g: ["#18181b", "#71717a"], acc: "#3f3f46", hlTx: "#ffffff",
    bg: "#f7f7f5", glow1: "#ececea", glow2: "#ececea", glow: .6 },
  { id: "K1", pair: "W1", family: "mono", name: "Pure black", mode: "dark", note: "true black, white ink",
    g: ["#ffffff", "#d4d4d8"], acc: "#e4e4e7", hlTx: "#000000",
    bg: "#000000", glow1: "#18181b", glow2: "#18181b", glow: .7 },
  { id: "K2", pair: "W2", family: "mono", name: "Graphite", mode: "dark", note: "soft black, silver gradient",
    g: ["#fafafa", "#a1a1aa"], acc: "#d4d4d8", hlTx: "#0a0a0a",
    bg: "#0b0b0c", glow1: "#1c1c1f", glow2: "#202024", glow: .8 },
];

window.applyTheme = function (t, root) {
  const s = (root || document.documentElement).style;
  const L = t.mode === "light";
  document.documentElement.dataset.mode = t.mode;
  const set = (k, v) => s.setProperty("--" + k, v);
  set("grad", `linear-gradient(90deg, ${t.g.join(", ")})`);
  set("grad-v", `linear-gradient(180deg, ${t.g.join(", ")})`);
  set("g1", t.g[0]); set("g2", t.g[t.g.length - 1]); set("acc", t.acc); set("hl-tx", t.hlTx);
  set("bg", t.bg);
  set("glow1", t.glow1); set("glow2", t.glow2);
  set("glow-o", String(L ? t.glow : t.glow * .75));
  set("ink", L ? "#0b1220" : "#e7ecf5");
  set("ink-2", L ? "#1e293b" : "#c7d0de");
  set("mu", L ? "#5b6678" : "#8b95a7");
  set("mu-2", L ? "#8a94a6" : "#5d6779");
  set("nav", L ? "rgba(248,250,252,.78)" : "rgba(5,8,18,.66)");
  set("line", L ? "rgba(15,23,42,.09)" : "rgba(255,255,255,.07)");
  set("line-2", L ? "rgba(15,23,42,.16)" : "rgba(255,255,255,.13)");
  set("card", L ? "rgba(255,255,255,.72)" : "rgba(255,255,255,.025)");
  set("card-2", L ? "rgba(255,255,255,.92)" : "rgba(255,255,255,.05)");
  set("grid", L ? "rgba(15,23,42,.045)" : "rgba(255,255,255,.035)");
  set("net-a", L ? ".20" : ".28");
};
