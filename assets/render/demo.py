"""Writes hygiene's README demo: an animated SVG that mirrors `hygiene --list` output."""
import sys
from xml.sax.saxutils import escape

out = sys.argv[1]
CW, X0, DUR = 7.8, 28, 18
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
ROWS = [
    ("Windows Temp", "413.1 MB", "user temp files (safe)"),
    ("Dev package caches", "1.20 GB", "npm, yarn, pnpm, pip, uv, cargo, go, gradle..."),
    ("Browser caches", "1.41 GB", "Chrome/Edge/Brave/Firefox - close browsers first"),
    ("Editor / IDE caches", "212.4 MB", "VS Code, Cursor, JetBrains caches & logs"),
    ("App caches", "318.7 MB", "Discord, Slack, Spotify, Teams, Store, OneDrive"),
    ("GPU shader caches", "96.3 MB", "NVIDIA/AMD/Intel/D3D caches (they rebuild)"),
    ("Thumbnail / icon caches", "58.2 MB", "regenerate; restart explorer if locked"),
    ("Crash dumps & reports", "12.5 MB", "user crash dumps and error reports"),
    ("Codex runtimes", "0 B", "Codex CLI runtime cache"),
    ("HuggingFace & AI caches", "2.31 GB", "HF, torch, whisper, keras (re-downloadable)"),
    ("Docker cleanup", "874.0 MB", "dangling images, build cache, stopped containers"),
    ("WSL dev caches", "640.9 MB", "sccache, pip, Gradle, HF, apt archives (WSL)"),
    ("Recycle Bin", "127.6 MB", "empties the recycle bin"),
    ("Windows Update cache (needs admin)", "1.05 GB", "update downloads + Delivery Optimization"),
    ("System temp, logs, dumps (needs admin)", "301.2 MB", "Windows\\Temp, logs, Prefetch, dumps, WER"),
    ("Post-upgrade leftovers (needs admin)", "2.80 GB", "WinREAgent, Windows.old, upgrade/driver leftovers"),
    ("WinSxS cleanup (DISM) (needs admin)", "0 B", "DISM component store; takes several minutes"),
]
TOTAL = "11.75 GB"

def to_mb(s):
    n, u = s.split()
    return float(n) * {"B": 1 / 1048576, "KB": 1 / 1024, "MB": 1, "GB": 1024}[u]
assert abs(sum(to_mb(r[1]) for r in ROWS) / 1024 - float(TOTAL.split()[0])) < 0.01, "total does not match rows"
assert all(len(r[0]) <= 38 for r in ROWS)

def show(t):
    return (f'<animate attributeName="opacity" dur="{DUR}s" repeatCount="indefinite" '
            f'calcMode="discrete" values="0;1;0" keyTimes="0;{t:.3f};0.985"/>')

row_y0, row_h = 154, 20
total_y = row_y0 + (len(ROWS) - 1) * row_h + 36
H = total_y + 26
W = 880
num_x, label_x = X0 + 5 * CW, X0 + 7 * CW
size_x = label_x + 48 * CW
desc_x = size_x + 2 * CW
cmd_x, cmd_w = X0 + 17 * CW, 14 * CW

p = []
p.append(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Sample output of hygiene --list: 17 cleanup items with their sizes and a total of {TOTAL} reclaimable.">
  <title>hygiene --list (sample output)</title>
  <defs>
    <clipPath id="win"><rect width="{W}" height="{H}" rx="14"/></clipPath>
    <clipPath id="cmd"><rect x="{cmd_x - 1:.1f}" y="56" width="{cmd_w + 4:.1f}" height="24"><animate attributeName="width" dur="{DUR}s" repeatCount="indefinite" values="0;0;{cmd_w + 4:.1f};{cmd_w + 4:.1f};0" keyTimes="0;0.02;0.07;0.985;1"/></rect></clipPath>
  </defs>
  <g clip-path="url(#win)">
    <rect width="{W}" height="{H}" fill="#0F172A"/>
    <rect width="{W}" height="40" fill="#1E293B"/>
    <rect y="40" width="{W}" height="1" fill="#334155"/>
    <circle cx="24" cy="20" r="6" fill="#ff5f57"/>
    <circle cx="44" cy="20" r="6" fill="#febc2e"/>
    <circle cx="64" cy="20" r="6" fill="#28c840"/>
    <text x="{W / 2}" y="24.5" text-anchor="middle" font-family="{SANS}" font-size="12.5" fill="#94A3B8">hygiene - sample output</text>
    <g font-family="{MONO}" font-size="13" fill="#E2E8F0">
      <text x="{X0}" y="72" fill="#94A3B8" textLength="{16 * CW:.1f}" lengthAdjust="spacingAndGlyphs">PS C:\\Users\\dev&gt;</text>
      <text x="{cmd_x:.1f}" y="72" font-weight="700" textLength="{cmd_w:.1f}" lengthAdjust="spacingAndGlyphs" clip-path="url(#cmd)">hygiene --list</text>
      <g>{show(0.09)}
        <text x="{X0}" y="98" font-weight="700" fill="#FFFFFF" textLength="{7 * CW:.1f}" lengthAdjust="spacingAndGlyphs">hygiene</text>
        <text x="{X0 + 8 * CW:.1f}" y="98" fill="#94A3B8">v0.4.1 - cleaner for Windows + WSL dev machines</text>
      </g>
      <g>{show(0.105)}
        <text x="{X0}" y="118" fill="#94A3B8">scanning... (WSL sizes take a few seconds)</text>
      </g>''')
for i, (label, size, desc) in enumerate(ROWS):
    y = row_y0 + i * row_h
    p.append(f'''      <g>{show(0.19 + i * 0.006)}
        <text x="{num_x:.1f}" y="{y}" text-anchor="end">{i + 1}.</text>
        <text x="{label_x:.1f}" y="{y}">{escape(label)}</text>
        <text x="{size_x:.1f}" y="{y}" text-anchor="end" fill="#2DD4BF">{size}</text>
        <text x="{desc_x:.1f}" y="{y}" fill="#94A3B8">{escape(desc)}</text>
      </g>''')
p.append(f'''      <g>{show(0.31)}
        <text x="{X0 + 2 * CW:.1f}" y="{total_y}" font-weight="700" fill="#FFFFFF">Total reclaimable:</text>
        <text x="{X0 + 22 * CW:.1f}" y="{total_y}" font-weight="700" fill="#2DD4BF">{TOTAL}</text>
      </g>
    </g>
  </g>
  <rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="13.5" fill="none" stroke="#334155"/>
</svg>
''')
open(out, "w").write("\n".join(p))
print("wrote", out, f"{W}x{H}")
