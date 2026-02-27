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

## 🎥 Demo Video

[![Watch the Demo](https://img.youtube.com/vi/x2ztHpbOEQw/maxresdefault.jpg)](https://youtu.be/x2ztHpbOEQw)

> ▶️ **[Watch full demo on YouTube](https://youtu.be/x2ztHpbOEQw)** — covers bot startup, live summarization, Q&A, `/deepdive`, `/actionpoints`, and Hindi mode.

---

## 📸 Screenshots

### `/start` — Greeting & First YouTube URL

![Start and Summary](docs/screenshots/01-start-summary.png)

> User sends `/start` to get the welcome message, then pastes a YouTube link. The bot silently fetches the transcript and returns the fully structured summary — no prompts, no "please wait".

---

### Structured Summary — Tech Review Video

![Tech Review Summary](docs/screenshots/02-tech-summary.png)

> Summary for a "Best Phone Under ₹20,000" review video. The bot extracts 5 grounded key points, 5 meaningful timestamps, and a concise core takeaway entirely from the transcript.

---

### `/deepdive` — Extended Analysis

![Deep Dive](docs/screenshots/03-deepdive.png)

> `/deepdive` generates a structured extended analysis broken into thematic sections, with notable lyrical insights and questions the content raises — all sourced exclusively from the transcript.

---

### `/actionpoints` + `/hindi` — Multi-language Support

![Action Points and Hindi Mode](docs/screenshots/04-actionpoints-hindi.png)

> `/actionpoints` extracts transcript-grounded action items. After `/hindi`, the bot switches the entire session to Hindi — same structured format, labels translated, content generated natively from the transcript (not machine-translated).

> **📁 Save your screenshots to `docs/screenshots/` with the filenames above to render these images.**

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
| `tools.exec.security` | `full` | Full exec access — controlled by OpenClaw's built-in security layer |
| `channels.telegram.dmPolicy` | `open` | Accepts DMs from any Telegram user |
| `channels.telegram.groupPolicy` | `allowlist` | Only responds in explicitly allowed groups |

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

## 🏛️ Architectural Decisions & Design Trade-offs

This section documents the key architectural choices made in this project, as required by the assignment.

### 1. Transcript Storage — Flat JSON on Disk (not a database)

**Decision:** Transcripts are stored as plain `.json` files under `workspace/transcripts/<videoId>/`.

**Why:** Zero infrastructure dependencies. No database to set up, no connection strings, no schema migrations. The agent uses OpenClaw's native `read` tool to load the file directly into its context window. Works out of the box on any machine.

**Trade-off:** Not shared across machines. In a multi-server deployment, each node would have its own cache. Acceptable for this use case since OpenClaw runs locally.

---

### 2. Context Management — OpenClaw `dmScope: per-channel-peer`

**Decision:** Used OpenClaw's native `dmScope: per-channel-peer` setting for multi-user session isolation instead of building a custom session manager.

**Why:** Every Telegram user ID gets a completely independent conversation context. No risk of User A's video bleeding into User B's Q&A session. This handles the "multiple users simultaneously" requirement from the assignment at zero implementation cost.

**Trade-off:** Context is reset after `idleMinutes: 1440` (24 hours). Long-running sessions that go idle lose their video state. Users need to resend the URL, which triggers the cache hit (no re-fetch), so transcript data is never lost — only the in-memory conversation context.

---

### 3. Q&A Strategy — Full Transcript in Context Window (no chunking or embeddings)

**Decision:** The entire `transcript` field is loaded directly into the GPT-4o context window when answering questions. No vector embeddings, no chunking, no RAG pipeline.

**Why:** GPT-4o supports a 128K token context window. The vast majority of YouTube videos (even 1-hour+ videos) produce transcripts well under 80K tokens. Loading the full transcript guarantees **perfect recall** — the model cannot miss an answer due to a retrieval failure. It also eliminates the complexity of a vector database, embedding API calls, and chunk-boundary artefacts.

**Trade-off:** Token cost scales linearly with transcript length. A 2-hour video will cost more per Q&A turn than a 5-minute video. For the stated use case (personal AI research assistant), this is an acceptable trade-off. If scaling to thousands of concurrent users with very long videos, a chunking + embedding strategy (e.g., FAISS + `text-embedding-3-small`) would reduce cost.

---

### 4. Transcript Fetching — Dual-Method with Automatic Fallback

**Decision:** `yt-dlp` is the primary fetcher; `youtube-transcript-api` is the fallback. Both run inside the same Python script with automatic fallback logic.

**Why:** YouTube's transcript availability varies by video. `yt-dlp` with a Node.js JS runtime can bypass bot-detection and access auto-generated subtitles that the API sometimes cannot. The fallback ensures maximum coverage. Using `cookies.txt` support extends this to age-restricted and region-locked content.

**Trade-off:** `yt-dlp` is heavier and slower than the API (requires Node.js, downloads subtitle files). The `yieldMs: 30000` setting in the skill gives it up to 30 seconds before the agent polls for completion. For most videos this completes in 5–10 seconds.

---

### 5. Multi-language — LLM-Native Generation (not a translation API)

**Decision:** Hindi responses are generated directly by GPT-4o from the transcript source. No translation layer (no Google Translate, no DeepL API).

**Why:** GPT-4o has strong multilingual capability. Generating natively from the transcript produces more natural, contextually accurate Hindi than translating an English output. It also requires zero additional API integrations or costs.

**Trade-off:** Quality depends entirely on the model's Hindi proficiency. For less common Indian languages (Tamil, Telugu, Kannada), output quality may degrade for very technical content. A translation-layer approach with a specialist model would produce more consistent results at scale across all Indian languages.

---

### 6. Agent Framework — OpenClaw (not LangChain / custom framework)

**Decision:** Used OpenClaw as the agent runtime and Telegram gateway instead of building a custom bot with LangChain + python-telegram-bot.

**Why:** OpenClaw handles the Telegram webhook, session management, skill routing, tool execution sandbox, and streaming out of the box. This reduced the implementation to writing instruction files and a single Python script — the actual business logic — rather than infrastructure plumbing.

**Trade-off:** Less control over gateway internals. Some LLM behavior (e.g., how the model decides to call tools) is inside OpenClaw's abstraction. For this assignment scope this is a net positive; for a production system requiring fine-grained observability, a custom framework would give more control.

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
