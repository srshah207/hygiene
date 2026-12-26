<p align="center">
  <img src="assets/icon.svg" alt="hygiene" width="96">
</p>

<h1 align="center">hygiene</h1>

<p align="center">
  <b>The dev-machine cleaner for Windows + WSL.</b><br>
  One binary, zero dependencies, fully offline, no telemetry — it finds the
  gigabytes your caches quietly accumulate and gives you a safe, reviewed
  list to reclaim.
</p>

<p align="center">
  <a href="https://github.com/srshah207/hygiene/actions/workflows/ci.yml"><img src="https://github.com/srshah207/hygiene/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://github.com/srshah207/hygiene/releases/latest"><img src="https://img.shields.io/github/v/release/srshah207/hygiene" alt="Latest release"></a>
  <a href="https://github.com/srshah207/hygiene/releases"><img src="https://img.shields.io/github/downloads/srshah207/hygiene/total" alt="Downloads"></a>
  <img src="https://img.shields.io/badge/platform-Windows%20%2B%20WSL-0D9488" alt="Platform: Windows + WSL">
  <img src="https://img.shields.io/badge/dependencies-0-0D9488" alt="Dependencies: 0">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="License: MIT"></a>
</p>

<p align="center">
  <a href="#install">Install</a> ·
  <a href="#usage">Usage</a> ·
  <a href="#what-it-cleans">What it cleans</a> ·
  <a href="#safety-model">Safety model</a> ·
  <a href="#what-hygiene-deliberately-never-touches">What it never touches</a>
</p>

<p align="center">
  <img src="assets/demo.svg" width="880" alt="Sample output of hygiene --list: 17 cleanup items with their sizes and a total of 11.75 GB reclaimable.">
</p>

<p align="center"><sub>Sample output of <code>hygiene --list</code>. It shows sizes and cleans nothing.</sub></p>

<table>
  <tr>
    <td width="33%" valign="top"><b>Safe by design</b><br>Every path it deletes is a hardcoded allowlist entry. Nothing is found by wildcard at delete time, and symlinks are never followed.</td>
    <td width="33%" valign="top"><b>One small binary</b><br>A single ~350 KB <code>.exe</code> with zero dependencies. Nothing to install and nothing left behind.</td>
    <td width="33%" valign="top"><b>Fully offline</b><br>No network access and no telemetry. It only talks to your disk.</td>
  </tr>
  <tr>
    <td valign="top"><b>Built for dev machines</b><br>17 cleanup items, from npm, pip, cargo and Gradle caches to GPU shader caches and crash dumps.</td>
    <td valign="top"><b>WSL and Docker aware</b><br>Cleans caches in every WSL distro and shrinks WSL and Docker disk images.</td>
    <td valign="top"><b>Preview first</b><br><code>--list</code> and <code>--dry-run</code> show exactly what would go before anything is touched.</td>
  </tr>
</table>

## Why

Developer machines leak disk space in places Explorer doesn't tell you about:
package-manager caches, shader caches, crash dumps, WSL distro caches, and
Windows servicing data. Generic cleaners either miss the dev-specific caches
or take liberties with your data.

`hygiene` is a small, auditable tool with one rule: **every path it deletes is
an explicit allowlist entry, reviewed in the source you are running.**

## Install

### Download

In PowerShell:

```powershell
iwr https://github.com/srshah207/hygiene/releases/latest/download/hygiene-windows-x86_64.exe -OutFile hygiene.exe
.\hygiene.exe --list        # shows sizes, cleans nothing
```

Then move `hygiene.exe` to a folder on your `PATH`. You can also download it
by hand from [Releases](../../releases).

To verify the download, compare this hash with the
`hygiene-windows-x86_64.exe.sha256` file on the release page:

```powershell
(Get-FileHash hygiene.exe -Algorithm SHA256).Hash.ToLower()
```

### Build from source

Requires Rust 1.70+ (build-time only).

```powershell
cargo build --release        # → target\release\hygiene.exe
```

Cross-compiling from Linux/WSL:

```bash
# with system mingw-w64
sudo apt install mingw-w64
rustup target add x86_64-pc-windows-gnu
./build.sh

# no-sudo fallback: see the header of build.sh (uses rust-lld + HYGIENE_W64)
```

## Usage

```text
hygiene                     scan, pick items interactively, clean
hygiene --list              show sizes, clean nothing
hygiene --all --yes         clean all non-admin items without prompts
hygiene --only 2,5 --yes    clean specific items (ranges ok: 3-6)
hygiene --all --dry-run     preview exactly what --all would clean
hygiene compact-docker      shrink the Docker disk image (one UAC prompt)
hygiene compact-wsl         trim + shrink all WSL distro disks (one UAC prompt)
```

Items 14–17 touch system locations and require an elevated terminal; when run
without admin they are clearly marked and skipped. Exit code is `0` on
success, `2` on usage errors.

## What it cleans

| # | Item | Scope |
|---|------|-------|
| 1 | Windows Temp | user temp files |
| 2 | Dev package caches | npm, yarn, pnpm, bun, pip, uv, poetry, conda, NuGet, cargo registry, Go build/mod, Gradle, Pub, Cypress, Electron, node-gyp, Puppeteer |
| 3 | Browser caches | Chrome, Edge, Brave, Chromium, Vivaldi, Firefox (all profiles) |
| 4 | Editor / IDE caches | VS Code, Cursor, VSCodium, Windsurf, JetBrains caches & logs |
| 5 | App caches | Discord, Slack, Spotify, Teams, Microsoft Store, OneDrive logs, Steam htmlcache |
| 6 | GPU shader caches | NVIDIA, AMD, Intel, D3D (they rebuild automatically) |
| 7 | Thumbnail / icon caches | Explorer thumbcache/iconcache + cache dirs |
| 8 | Crash dumps & reports | user CrashDumps, WER |
| 9 | Codex runtimes | Codex CLI runtime cache |
| 10 | HuggingFace & AI caches | HF, torch, whisper, keras (re-downloadable) |
| 11 | Docker cleanup | stopped containers, dangling images, build cache, unused networks |
| 12 | WSL dev caches | sccache, pip, pnpm, uv, npm, Gradle, HF, torch, apt archives — **all distros** |
| 13 | Recycle Bin | empties it |
| 14 | Windows Update cache | `SoftwareDistribution` + Delivery Optimization (**admin**) |
| 15 | System temp, logs, dumps | `Windows\Temp`, Logs, Panther, Prefetch, Minidump, WER (**admin**) |
| 16 | Post-upgrade leftovers | `$WinREAgent`, `Windows.old`, `$GetCurrent`, upgrade/driver leftovers (**admin**) |
| 17 | WinSxS cleanup (DISM) | `Dism /StartComponentCleanup` without `/ResetBase` (**admin**) |

Plus **compaction**: `hygiene compact-docker` and `hygiene compact-wsl` shrink
VHDX disk images (filesystem trim + `diskpart compact vdisk` under one UAC),
and Docker Desktop is restarted afterwards only if it was running.

## Safety model

- **Allowlist only** — every deletion target is hardcoded; nothing is
  discovered by wildcard at delete time.
- **Symlinks are never followed or deleted** during scan or clean.
- **Locked files are skipped**, not forced (best-effort deletion).
- **`--dry-run`** shows the exact item list before anything is touched.
- **Admin items are gated** behind an elevated terminal; no self-elevation
  except the explicitly requested `compact-*` flows.
- **No network access, no telemetry.** The only external programs used are
  built-in Windows ones (`powershell`, `takeown`, `icacls`, `diskpart`,
  `dism`, `tasklist`, `whoami`) plus `wsl` and `docker` if you have them.

## What hygiene deliberately never touches

| Excluded | Reason |
|----------|--------|
| `hiberfil.sys` / `pagefile.sys` | Power the OS; manage via `powercfg`, never delete |
| System Restore points | Your recovery net for bad updates |
| Windows Event Logs | Required for diagnosing failures |
| `Windows\Installer` / deep WinSxS surgery | Breaks uninstall/repair; only the official DISM cleanup |
| Docker volumes | May contain databases (e.g. self-hosted services) |
| WSL `ms-playwright` and browser bundles | Re-download cost exceeds the space saved |
| `~/.m2`, global package stores | Re-download churn without meaningful savings |
| Your projects, documents, and personal files | Never. |

## Project layout

```text
src/
  main.rs       entry point: parse args, dispatch
  cli.rs        argument parsing + --help (unit-tested)
  session.rs    the default scan → select → clean flow
  catalog.rs    the item catalog: what hygiene may clean
  model.rs      shared types + the Cleaner strategy trait
  cleaners/     one strategy per category (browser, docker, wsl, windows)
  compact.rs    compact-docker / compact-wsl flows
  platform.rs   process, elevation, console helpers
  fsutil.rs     filesystem measure/delete helpers
  ui.rs         colors, sizes, terminal setup
```

## Development

```bash
cargo test                   # unit tests (parsing, selection, sizes)
cargo clippy --all-targets   # zero warnings
cargo fmt --check
```

CI builds and tests on every push; tagged releases (`v*`) publish a
checksummed `hygiene-windows-x86_64.exe` on GitHub Releases.

## Contributing

Issues and PRs are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md). The one
hard rule: keep the safety model intact.

Found a way to make `hygiene` delete something it should not? Please report
it privately — see [SECURITY.md](SECURITY.md).

## License

[MIT](LICENSE)
