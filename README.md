<div align="center">

# 🎬 Rexus YS

### *Your Intelligent YouTube Video Assistant — Powered by OpenClaw*

> **Summarize any YouTube video. Ask anything about it. Get answers grounded strictly in the transcript — no hallucinations, ever.**

[![Platform](https://img.shields.io/badge/Platform-Telegram-2CA5E0?style=for-the-badge&logo=telegram&logoColor=white)](https://telegram.org)
[![Runtime](https://img.shields.io/badge/Runtime-OpenClaw-FF6B35?style=for-the-badge)](https://openclaw.dev)
[![Model](https://img.shields.io/badge/Model-GPT--4o-412991?style=for-the-badge&logo=openai&logoColor=white)](https://openai.com)
[![Language](https://img.shields.io/badge/Script-Python_3-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-22C55E?style=for-the-badge)](LICENSE)

</div>

---

## 📖 What Is Rexus YS?

**Rexus YS** (YT Sage) is a production-ready Telegram bot that transforms any YouTube video into a clean, structured summary and becomes an instant Q&A expert on that video's content — all in seconds.

Drop a YouTube link. Get a beautifully formatted summary with key points, important timestamps, and a core takeaway. Then ask follow-up questions, request a deep-dive analysis, extract action items, or switch the entire conversation to Hindi — Rexus YS handles it all.

The defining principle: **every answer is grounded exclusively in the video's transcript**. The bot will never confuse what *you* said with what was *in the video*.

---

## ✨ Features at a Glance

| Feature | Description |
|---|---|
| 🎯 **Auto-Summarize** | Drop a YouTube URL — a structured summary is generated instantly, no prompts needed |
| 🔒 **Grounded Q&A** | Answers come *only* from the transcript file; hallucination is architecturally impossible |
| 🌍 **Hindi Mode** | Native Hindi responses via `/hindi` — not machine-translated, but model-generated from source |
| ⚡ **Transcript Cache** | Fetched transcripts are written to disk; repeat queries cost zero API calls |
| 🔍 **Deep Dive** | `/deepdive` generates a sectioned extended analysis with notable insights |
| ✅ **Action Points** | `/actionpoints` extracts concrete, transcript-grounded action items |
| 👤 **Per-User Isolation** | Each Telegram user gets a fully independent session context via `dmScope: per-channel-peer` |
| 🔁 **Dual Fetch Methods** | Primary: `yt-dlp` with Node.js runtime. Fallback: `youtube-transcript-api`. Maximum reliability. |

---

## 🏗️ Architecture Overview

```
User (Telegram)
      │
      ▼
┌─────────────────────────────────────────┐
│   OpenClaw Gateway  (grammY)            │
│   ┌─────────────────────────────────┐   │
│   │  Session Isolation              │   │
│   │  dmScope: per-channel-peer      │   │
│   │  (unique context per user ID)   │   │
│   └─────────────────────────────────┘   │
└─────────────────────────────────────────┘
      │
      ▼
┌─────────────────────────────────────────┐
│   OpenClaw Agent Runtime                │
│                                         │
│   Reads: AGENTS.md  ──► System Rules    │
│   Reads: SOUL.md    ──► Persona & Tone  │
│   Reads: SKILL.md   ──► Step-by-Step    │
│               youtube-summarizer        │
└─────────────────────────────────────────┘
      │
      ▼  YouTube URL detected
┌─────────────────────────────────────────┐
│   exec tool                             │
│   Runs: fetch_transcript.py             │
│                                         │
│   ┌───────────────┐  ┌───────────────┐  │
│   │  Method 1     │  │  Method 2     │  │
│   │  yt-dlp       │  │  youtube-     │  │
│   │  (Node.js     │  │  transcript-  │  │
│   │   runtime)    │  │  api          │  │
│   └───────────────┘  └───────────────┘  │
│             ▼ on success                │
│   Writes transcript.json + metadata.json│
│   to: workspace/transcripts/<videoId>/ │
└─────────────────────────────────────────┘
      │
      ▼
┌─────────────────────────────────────────┐
│   read tool                             │
│   Reads: transcripts/<videoId>/         │
│          transcript.json                │
│                                         │
│   Agent generates summary / Q&A answer  │
│   strictly from transcript field        │
└─────────────────────────────────────────┘
      │
      ▼
   User (Telegram)
```

---

## 📁 Project Structure

```
OpenClaw Assignment/
├── openclaw.json                        # Platform config (model, Telegram, tools, sessions)
├── README.md
└── workspace/
    ├── AGENTS.md                        # Core system prompt & absolute behavioral rules
    ├── SOUL.md                          # Persona, tone, and communication style
    ├── IDENTITY.md                      # Bot name, emoji, tagline, version
    ├── TOOLS.md                         # Tool usage reference (exec, read, write)
    ├── HEARTBEAT.md                     # Periodic task scheduler (currently idle)
    ├── USER.md                          # Per-user context store (populated at runtime)
    ├── cookies.txt                      # Optional YouTube cookies for authenticated fetching
    │
    ├── skills/
    │   └── youtube-summarizer/
    │       ├── SKILL.md                 # 7-step skill definition (the brain of the bot)
    │       ├── fetch_transcript.py      # Python transcript fetcher (dual-method)
    │       ├── requirements.txt         # yt-dlp, youtube-transcript-api
    │       ├── setup_venv.sh            # Venv bootstrap script
    │       └── tmp/                     # Temporary subtitle file staging area
    │
    └── transcripts/                     # Disk cache — one folder per video
        └── <videoId>/
            ├── transcript.json          # Full transcript text + metadata
            └── metadata.json            # Title, language, method, length, timestamp
```

---

## 💬 Slash Command Reference

| Command | Behaviour |
|---|---|
| *(YouTube URL)* | Silently fetches, caches, and returns the structured summary immediately |
| `/summary` | Re-generates the summary for the current video from cache |
| `/deepdive` | Extended sectioned analysis with notable insights and questions raised |
| `/actionpoints` | Extracts all explicit action items from the transcript |
| `/hindi` | Switches all responses to Hindi for the session |
| `/english` | Switches back to English |
| `/start` | Displays the welcome greeting |

---

## 📋 Summary Output Format

Every video summary follows this exact, consistent structure:

```
🎥 *Title:* The video title

📌 *Key Points:*
1. First key point from transcript
2. Second key point from transcript
3. Third key point from transcript
4. Fourth key point from transcript
5. Fifth key point from transcript

⏱ *Important Timestamps:*
• [~0:00] — What happens at this point
• [~X:XX] — What happens here
• [~X:XX] — What happens here

🧠 *Core Takeaway:*
The single most important insight from the video.

💬 Ask me anything about this video, or use:
/deepdive — extended analysis
/actionpoints — extract action items
/hindi — switch to Hindi responses
```

---

## ⚙️ Configuration (`openclaw.json`)

| Key | Value | Purpose |
|---|---|---|
| `model` | `openai/gpt-4o` | LLM used for summarization and Q&A |
| `dmScope` | `per-channel-peer` | Isolates session context per Telegram user |
| `session.reset` | `idle: 1440 min` | Resets session after 24h of inactivity |
| `sandbox.mode` | `off` | Allows real exec and file system access |
| `tools.exec.security` | `allowlist` | Restricts exec to Python, pip, grep, cat, wc |
| `channels.telegram.allowFrom` | `["Horridbeast"]` | Whitelists authorized Telegram users |

---

## 🐍 Transcript Fetcher — `fetch_transcript.py`

The Python script is the core data acquisition engine. It operates independently of the LLM and writes results directly to disk.

### Dual-Method Fetch Strategy

```
Attempt Method 1: yt-dlp
  └─ Downloads auto-generated/manual subtitles as JSON3
  └─ Uses Node.js JS runtime for bot-detection evasion
  └─ Optional: cookies.txt for authenticated sessions
  └─ Parses subtitle events → clean transcript string
  └─ Fetches video title via yt-dlp --print title
  
  On failure ▼

Attempt Method 2: youtube-transcript-api
  └─ Direct API call to YouTube's transcript endpoint
  └─ Prefers English; falls back to any available language
  └─ Fetches title via yt-dlp as secondary call
  
  On failure ▼

Returns structured error JSON with error_type field
```

### Output — Cached to Disk

**`transcript.json`**
```json
{
  "status": "success",
  "videoId": "dQw4w9WgXcQ",
  "title": "Rick Astley - Never Gonna Give You Up (Official Video) (4K Remaster)",
  "transcript": "We're no strangers to love...",
  "language": "en-de-DE",
  "method": "yt-dlp",
  "fetched_at": "2026-02-26T04:30:40.766678Z"
}
```

**`metadata.json`**
```json
{
  "videoId": "dQw4w9WgXcQ",
  "title": "Rick Astley - Never Gonna Give You Up (Official Video) (4K Remaster)",
  "language": "en-de-DE",
  "transcript_length": 1704,
  "method": "yt-dlp",
  "fetched_at": "2026-02-26T04:30:40.766678Z"
}
```

---

## 🧠 Core Design Principles

### 1. Zero-Hallucination Q&A
The agent is instructed at multiple enforcement layers (AGENTS.md, SOUL.md, SKILL.md) that **it must read the transcript file before answering any question**. There is no path where the model answers from general knowledge. If the answer isn't in the transcript, the bot replies with exactly one phrase: *"This topic is not covered in the video."*

### 2. Silent Execution
The bot never narrates its process. It never says "fetching...", "loading...", or "please wait". It executes silently and delivers the final output — this is enforced as an absolute rule in every instruction file.

### 3. Token-Optimized Caching
Python writes the full transcript to disk. The LLM only processes text, never generates it. For repeat queries on the same video, the `exec` step is skipped entirely. This reduces latency and token cost substantially on popular videos.

### 4. Structural Consistency
Output format is defined once and enforced strictly. The structured summary format, deep-dive format, and action-points format never deviate. This makes the bot's output predictable and easy to read in Telegram's markdown rendering.

---

## 🚀 Getting Started

### Prerequisites
- [Node.js](https://nodejs.org/) (required by `yt-dlp`'s JS runtime for YouTube bot-detection bypass)
- Python 3.8+
- An OpenClaw account with a configured workspace
- A Telegram bot token (from [@BotFather](https://t.me/BotFather))

### Installation

**1. Clone the repository**
```bash
git clone <your-repo-url>
cd "OpenClaw Assignment"
```

**2. Set up the Python virtual environment**
```bash
cd workspace/skills/youtube-summarizer
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux
pip install -r requirements.txt
```

**3. Configure `openclaw.json`**
- Set `channels.telegram.token` to your Telegram bot token
- Add your Telegram username to `channels.telegram.allowFrom`
- Set `agents.defaults.workspace` to the absolute path of your `workspace/` folder

**4. (Optional) Add Cookies for Restricted Videos**
Export your YouTube browser cookies to `workspace/cookies.txt` using a browser extension like *Get cookies.txt LOCALLY*. This enables transcript fetching for age-restricted or region-locked content.

**5. Launch via OpenClaw**
```bash
openclaw start
```

---

## 📦 Dependencies

| Package | Version | Purpose |
|---|---|---|
| `yt-dlp` | `>=2023.11.16` | Primary transcript fetcher via subtitle download |
| `youtube-transcript-api` | `>=0.6.2` | Fallback transcript fetcher via YouTube API |

---

## 🔐 Security Notes

- The `exec` tool is restricted to an **allowlist** (`python`, `pip`, `grep`, `cat`, `wc`) — no arbitrary shell command execution is possible.
- Telegram access is **whitelisted by username** — only users listed in `allowFrom` can interact with the bot.
- The `sandbox.mode: off` setting is required for disk read/write access; keep this in a trusted, private environment.

---

## 🗺️ Roadmap

- [ ] Multi-video session context (compare two videos)
- [ ] Timestamp-precise Q&A (return the exact moment in the video)
- [ ] Voice message summaries via TTS
- [ ] Web interface dashboard for transcript browsing
- [ ] Support for non-YouTube video platforms

---

<div align="center">

*Built with ❤️ By Rajas · Powered by OpenClaw and GPT-4o · Deployed on Telegram*

</div>
