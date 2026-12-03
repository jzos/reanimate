# `/reanimate` — Portable Video-to-HTML5 AI Agent Skill

![Reanimate Social Preview](./assets/reanimate-social-preview.png)

[![Agent Skills Standard](https://img.shields.io/badge/Agent%20Skills-SKILL.md-18e0a4?style=flat-square)](https://agentskills.io)
[![Platforms](https://img.shields.io/badge/AI%20Platforms-Claude%20%7C%20ChatGPT%20%7C%20Gemini%20%7C%20Grok%20%7C%20Hermes-0ea5e9?style=flat-square)](#supported-ai-platforms)
[![OS](https://img.shields.io/badge/OS-macOS%20%7C%20Windows%20%7C%20Linux-6366f1?style=flat-square)](#supported-operating-systems)
[![Zero Dependencies](https://img.shields.io/badge/HTML5%20Output-Zero%20Dependencies-10b981?style=flat-square)](#how-deterministic-cross-platform-matching-works)
[![License: MIT](https://img.shields.io/badge/License-MIT-f59e0b?style=flat-square)](./LICENSE)

**`/reanimate`** is a portable, open-standard AI Agent Skill (`SKILL.md`) that analyzes any **`.mp4`** or **`.mov`** animation and turns it into:

1. A **single-file, zero-dependency HTML5 / CSS3 / Vanilla JS preview** (`reanimate-preview.html`) that matches the video's exact layout, colors, typography, lighting, and animation speed.
2. A **deterministic cross-platform prompt** (`[REANIMATE-STRICT-SPEC v1]`) using normalized coordinates, exact color stops, fixed easing math, and a seeded PRNG (`4217`)—so pasting the prompt into **Claude, ChatGPT, Gemini, Grok, or Hermes** (even without uploading the video again) produces **visually identical animations** across every AI platform.

It also includes **Easy AI Skill Installer**, a zero-terminal double-click visual installer for non-developers on macOS and Windows.

---

## Table of Contents

- [Supported AI Platforms](#supported-ai-platforms)
- [Supported Operating Systems](#supported-operating-systems)
- [Quick Start Installation](#quick-start-installation)
  - [Option 1: Non-Developer One-Click Visual Installer (Mac & Windows)](#option-1-non-developer-one-click-visual-installer-mac--windows)
  - [Option 2: One-Line CLI Install (`npx skills`)](#option-2-one-line-cli-install-npx-skills)
  - [Option 3: Cloud Web Apps (Claude, Gemini, ChatGPT, Grok)](#option-3-cloud-web-apps-claude-gemini-chatgpt-grok)
- [How to Use `/reanimate`](#how-to-use-reanimate)
- [Repository Structure](#repository-structure)
- [How Deterministic Cross-Platform Matching Works](#how-deterministic-cross-platform-matching-works)
- [Troubleshooting](#troubleshooting)
- [License](#license)

---

## Supported AI Platforms

Built on the open **Agent Skills (`SKILL.md`)** specification with strict 2-field YAML frontmatter (`name` + `description`) for maximum compatibility across cloud web apps and local agents:

| AI Platform | App Type | Install Method | Trigger Command | Refresh After Install |
| :--- | :--- | :--- | :--- | :--- |
| **Hermes Agent** (Nous Research) | Local Agent | One-Click Installer (`~/.hermes/skills/` or `external_dirs`) | `/reanimate` | Run `/reset` in an open chat or start a new session |
| **Claude Code** | Local CLI / VS Code | One-Click Installer (`~/.claude/skills/`) or `npx skills` | `/reanimate` | Run `/reload-skills` or start a new session |
| **Claude (Web & Desktop Chat)** | Cloud Web / App | Upload `reanimate.zip` at `claude.ai/customize/skills` | `/reanimate` | Enable **Code execution and file creation**, toggle ON, open a **new chat** |
| **Gemini CLI** | Local CLI | One-Click Installer (`~/.gemini/skills/` or `~/.agents/skills/`) | `/reanimate` | Run `/skills reload` |
| **Gemini (Web & Mac App)** | Cloud Web / App | **Settings → Skills → Upload** `reanimate.zip` | `/reanimate` | Open a **new chat** after upload |
| **OpenAI Codex CLI** | Local CLI / IDE | One-Click Installer (`~/.agents/skills/`) or `npx skills` | `$reanimate` | Restart Codex if already open |
| **ChatGPT (Web & Desktop)** | Cloud Web / App | **Plugins → Skills → Upload** *(Business/Enterprise/Edu)* or paste `SKILL.md` into a **Project** *(Plus/Pro/Free)* | `@reanimate` *(Skills)*<br>`/reanimate` *(Project)* | Open a **new chat** after upload |
| **Grok Build** | Local CLI Agent | One-Click Installer (`~/.grok/skills/`) | `/reanimate` | Start a new Grok Build session |
| **Grok.com** | Cloud Web App | Paste `SKILL.md` into a **Grok Workspace** (or attach folder) | `/reanimate` *(inside Workspace)* | Works in any chat inside that Workspace |
| **Cursor / Copilot / Windsurf / Goose** | Local IDE / Agent | One-Click Installer (`~/.agents/skills/` + symlinks) | `/reanimate` or auto-trigger | Reload window if already open |

---

## Supported Operating Systems

| Operating System | One-Click Visual Installer | CLI (`npx skills`) / Manual Install | Optional Video Frame Inspector (`scripts/inspect_video.py`) |
| :--- | :--- | :--- | :--- |
| **macOS** (Apple Silicon & Intel, macOS 12+) | Native **`AI Skill Installer.app`** (no Terminal window) | Supported | Python 3 + optional `ffmpeg` / `Pillow` |
| **Windows** (Windows 10 & 11) | Silent **`AI Skill Installer (Windows).vbs`** + PowerShell fallback (works even without Python) | Supported | Python 3 + optional `ffmpeg` / `Pillow` |
| **Linux** (Ubuntu, Debian, Fedora, Arch, WSL2) | Run `python3 installer_server.py` (opens local browser wizard) | Supported | Python 3 + optional `ffmpeg` / `Pillow` |
| **Browser / Cloud Only** (ChromeOS, iPadOS, Mobile) | Upload `reanimate.zip` directly in Claude / Gemini / ChatGPT web settings | N/A | Uses each AI platform's native multimodal vision |

> **Privacy:** The local visual installer runs strictly on `127.0.0.1`, never connects to external servers, and shuts down immediately when you click **Close Installer**.

---

## Quick Start Installation

### Option 1: Non-Developer One-Click Visual Installer (Mac & Windows)

1. Download **`Easy-AI-Skill-Installer.zip`** from the [Releases](../../releases) page (or clone this repo).
2. Double-click the `.zip` file to extract the folder.
3. Launch the installer:
   - **macOS:** Right-click (or Control-click) **`AI Skill Installer.app`** → **Open → Open** *(first-time macOS Gatekeeper check only; double-click normally afterward)*.
   - **Windows:** Double-click **`AI Skill Installer (Windows).vbs`**.
4. In the browser window that opens:
   - **Step 1:** Confirm `/reanimate` is loaded (you can also drag & drop *any* future `SKILL.md` `.zip` here).
   - **Step 2:** Click the green **Install `/reanimate` into Hermes & All Selected Apps** button to install into every detected local AI agent automatically.
   - **Step 3:** Use the built-in **Show Ready-to-Upload ZIP**, **Copy Instructions**, and interactive **Claude Checklist** for cloud web apps.

### Option 2: One-Line CLI Install (`npx skills`)

Install globally across Claude Code, Codex, Gemini CLI, Cursor, and 70+ open-standard coding agents in one command:

```bash
npx skills add <YOUR-GITHUB-USERNAME>/reanimate --global
```

**Using Hermes Agent?** Point Hermes to the shared `~/.agents/skills` folder once in `~/.hermes/config.yaml` so every skill you install stays auto-synced without duplicates:

```yaml
skills:
  external_dirs:
    - ~/.agents/skills
```

### Option 3: Cloud Web Apps (Claude, Gemini, ChatGPT, Grok)

Cloud web apps store skills in your online account rather than on your hard drive. Upload **`reanimate.zip`** directly:

#### Claude (Web & Desktop Chat) — 4-Step Checklist
1. Go to **Settings → Capabilities** and turn **ON** **Code execution and file creation** *(also labeled **Create and edit files**)*.
2. Open [claude.ai/customize/skills](https://claude.ai/customize/skills) → click **`+` → Create skill → Upload a skill** → upload `reanimate.zip`.
3. Confirm the **`reanimate`** toggle switch is **ON**.
4. Open a **brand-new chat**, type `/reanimate`, verify it pops up in the autocomplete menu, and press Enter.

#### Gemini (Web & Mac App)
1. Go to **Settings → Skills → Upload** and upload `reanimate.zip`.
2. Open a **new chat** and type `/reanimate`.

#### ChatGPT (Web & Desktop)
- **Business / Enterprise / Edu / Healthcare:** Go to **Plugins → Skills → Create → Upload from your computer**, select `reanimate.zip`, wait for scan completion, then type `@reanimate` in a new chat.
- **Plus / Pro / Free:** Copy the contents of `skills/reanimate/SKILL.md` into a **ChatGPT Project's Instructions** so `/reanimate` works across every chat inside that project.

#### Grok.com (Web)
- Paste `skills/reanimate/SKILL.md` into a **Grok Workspace's Instructions** (or attach the files inside `skills/reanimate/`).

---

## How to Use `/reanimate`

### 1. Bare Command Check
Type `/reanimate` (or `[/reanimate]`) with nothing after it in a chat:
- **Response:** `Upload the mp4 video`
- Reply with an attached **`.mp4`** or **`.mov`** video file and the AI runs Mode A automatically.

### 2. Mode A — Video (`.mp4` or `.mov`) to HTML5 + Portable Prompt
Send `/reanimate` along with an attached `.mp4` or `.mov` animation. The AI will:
1. Inspect the video's resolution, duration, layout proportions, hex/RGBA color palette, fonts, blend modes, and motion speed (running `scripts/inspect_video.py` automatically when a local sandbox is available).
2. Build a **single-file, zero-dependency `reanimate-preview.html`** matching the video.
3. Output a standalone **`[REANIMATE-STRICT-SPEC v1]`** code block you can paste into any other AI platform.

### 3. Mode B — Strict Prompt Execution (No Video Needed)
Paste `/reanimate` followed by any `[REANIMATE-STRICT-SPEC v1]` block into Claude, ChatGPT, Gemini, Grok, or Hermes **without uploading the video**. The skill executes every coordinate, color stop, easing formula, speed constant, and PRNG seed literally so the output looks identical across platforms.

---

## Repository Structure

Structured for automatic discovery by `npx skills add`, `skills.sh`, Hermes Agent, Claude Code, Codex, and Gemini CLI:

```text
reanimate/
├── README.md
├── LICENSE
├── assets/
│   └── reanimate-social-preview.png      # 1280×640 GitHub Social Preview card
├── releases/
│   ├── reanimate.zip                     # Clean standalone ZIP for Claude / Gemini / ChatGPT upload
│   └── Easy-AI-Skill-Installer.zip       # Zero-terminal Mac (.app) & Windows (.vbs) visual installer
└── skills/
    └── reanimate/
        ├── SKILL.md                      # Core skill instructions (strict 2-field YAML frontmatter)
        ├── scripts/
        │   └── inspect_video.py          # Optional ffprobe/ffmpeg + Pillow keyframe & hex sampler
        └── references/
            ├── motion-spec-schema.json   # Deterministic Motion Spec schema
            └── base-template.html        # Locked DPR-aware HTML5 boilerplate + seeded PRNG (4217)
```

---

## How Deterministic Cross-Platform Matching Works

Most AI models diverge when asked to "recreate this animation" because one picks SVG, another picks CSS keyframes, and another calls `Math.random()`. **`/reanimate`** eliminates drift with four locks:

- **Normalized Geometry (`0.0–1.0`):** Every anchor, horizon, and size is expressed as a viewport fraction instead of arbitrary pixels.
- **Locked Rendering Stack:** Abstract lighting, glows, grids, halftones, and particles always render on a single full-viewport 2D `<canvas>` driven by elapsed wall-clock seconds `(now - startTime) / 1000`.
- **Seeded PRNG (`4217`):** Procedural mist, grain, and particle textures use a deterministic Lehmer PRNG instead of `Math.random()`.
- **Strict Back-to-Front Layer Order:** Every `[REANIMATE-STRICT-SPEC v1]` prompt lists exact gradient stops, blend modes (`screen`, `source-over`), and trigonometric/cubic-bezier formulas.

---

## Troubleshooting

- **Claude says `"/reanimate isn't installed in this session"`:**
  1. Confirm **Settings → Capabilities → Code execution and file creation** is **ON**.
  2. Upload `reanimate.zip` at [claude.ai/customize/skills](https://claude.ai/customize/skills) (local `~/.claude/skills/` does not sync up to Claude Web/Desktop Chat).
  3. Open a **brand-new chat** — chats started before uploading a skill will not see it.
- **macOS says `"AI Skill Installer.app" cannot be opened`:**
  Right-click (Control-click) the app → click **Open** → click **Open** again. You only need to do this once.
- **Video codec isn't readable in a chat-only AI window:**
  Upload 5 evenly spaced PNG screenshots (`0%`, `25%`, `50%`, `75%`, `100%`) plus the clip duration in seconds; `/reanimate` automatically falls back to frame-set mode.

---

## License

MIT License — free to use, modify, and share across personal and commercial projects.
