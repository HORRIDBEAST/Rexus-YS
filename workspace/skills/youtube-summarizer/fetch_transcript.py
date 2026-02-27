import sys
import json
import re
import os
from datetime import datetime


def extract_video_id(url: str):
    patterns = [
        r'(?:youtube\.com/watch\?.*v=)([a-zA-Z0-9_-]{11})',
        r'(?:youtu\.be/)([a-zA-Z0-9_-]{11})',
        r'(?:youtube\.com/shorts/)([a-zA-Z0-9_-]{11})'
    ]
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    return None


def get_cookies_path():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    workspace_dir = os.path.dirname(os.path.dirname(script_dir))
    cookies_path = os.path.join(workspace_dir, "cookies.txt")
    if os.path.exists(cookies_path):
        return cookies_path
    return None


def find_ytdlp():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(script_dir, "venv", "Scripts", "yt-dlp.exe"),
        os.path.join(script_dir, "venv", "bin", "yt-dlp"),
    ]
    for c in candidates:
        if os.path.exists(c):
            return c
    return "yt-dlp"


def fetch_via_ytdlp(url: str, video_id: str, cookies_path: str = None) -> tuple:
    import subprocess

    script_dir = os.path.dirname(os.path.abspath(__file__))
    tmp_dir = os.path.join(script_dir, "tmp")
    os.makedirs(tmp_dir, exist_ok=True)

    ytdlp_exe = find_ytdlp()

    cmd = [
        ytdlp_exe,
        "--skip-download",
        "--write-auto-subs",
        "--write-subs",
        "--sub-langs", "en.*,en-.*",
        "--sub-format", "json3",
        "--output", os.path.join(tmp_dir, "%(id)s.%(ext)s"),
        "--no-warnings",
        "--js-runtimes", "node",  # Node.js is already installed for OpenClaw
         "--remote-components", "ejs:github",
    ]
    if cookies_path:
        cmd += ["--cookies", cookies_path]
    cmd.append(url)

    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=90)

    subtitle_file = None
    for fname in os.listdir(tmp_dir):
        if video_id in fname and fname.endswith(".json3"):
            subtitle_file = os.path.join(tmp_dir, fname)
            break

    if not subtitle_file:
        raise FileNotFoundError(
            f"No subtitle file produced.\n"
            f"stdout: {proc.stdout[:400]}\n"
            f"stderr: {proc.stderr[:400]}"
        )

    with open(subtitle_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    text_parts = []
    for event in data.get("events", []):
        for seg in event.get("segs", []):
            t = seg.get("utf8", "").replace("\n", " ").strip()
            if t and t.strip():
                text_parts.append(t)

    full_text = re.sub(r'\s+', ' ', " ".join(text_parts)).strip()

    if not full_text:
        raise ValueError("Subtitle file exists but contained no text")

    language = "en"
    fname_base = os.path.basename(subtitle_file).replace(".json3", "")
    parts = fname_base.split(".")
    if len(parts) >= 2:
        language = parts[-1]

    title = f"YouTube Video ({video_id})"
    try:
        title_cmd = [ytdlp_exe, "--print", "title", "--no-download",
                     "--no-warnings", "--js-runtimes", "node"]
        if cookies_path:
            title_cmd += ["--cookies", cookies_path]
        title_cmd.append(url)
        res = subprocess.run(title_cmd, capture_output=True, text=True, timeout=20)
        if res.returncode == 0 and res.stdout.strip():
            title = res.stdout.strip().split("\n")[0]
    except Exception:
        pass

    for fname in os.listdir(tmp_dir):
        if video_id in fname:
            try:
                os.remove(os.path.join(tmp_dir, fname))
            except Exception:
                pass

    return full_text, language, title


def fetch_via_api(url: str, video_id: str, cookies_path: str = None) -> tuple:
    from youtube_transcript_api import YouTubeTranscriptApi

    kwargs = {}
    if cookies_path:
        kwargs["cookies"] = cookies_path

    transcript_list = YouTubeTranscriptApi.list_transcripts(video_id, **kwargs)

    transcript_obj = None
    for t in transcript_list:
        if 'en' in t.language_code:
            transcript_obj = t
            break
    if transcript_obj is None:
        for t in transcript_list:
            transcript_obj = t
            break

    if transcript_obj is None:
        raise ValueError("No transcript found in any language")

    entries = transcript_obj.fetch()
    full_text = " ".join([
        e.get("text", "").replace("\n", " ") for e in entries
    ])
    full_text = re.sub(r'\s+', ' ', full_text).strip()
    return full_text, transcript_obj.language_code


def fetch_transcript(url: str) -> dict:
    video_id = extract_video_id(url)
    if not video_id:
        return {
            "status": "error",
            "error_type": "invalid_url",
            "message": f"Could not extract video ID from URL: {url}",
            "videoId": None
        }

    cookies_path = get_cookies_path()
    ytdlp_error = None

    # Method 1: yt-dlp with Node.js runtime
    try:
        full_text, language, title = fetch_via_ytdlp(url, video_id, cookies_path)
        if full_text:
            return {
                "status": "success",
                "videoId": video_id,
                "title": title,
                "transcript": full_text,
                "language": language,
                "method": "yt-dlp",
                "fetched_at": datetime.utcnow().isoformat() + "Z"
            }
    except Exception as e:
        ytdlp_error = str(e)

    # Method 2: youtube-transcript-api with cookies
    try:
        full_text, language = fetch_via_api(url, video_id, cookies_path)

        title = f"YouTube Video ({video_id})"
        try:
            import subprocess
            ytdlp_exe = find_ytdlp()
            cmd = [ytdlp_exe, "--print", "title", "--no-download",
                   "--no-warnings", "--js-runtimes", "node"]
            if cookies_path:
                cmd += ["--cookies", cookies_path]
            cmd.append(url)
            res = subprocess.run(cmd, capture_output=True, text=True, timeout=20)
            if res.returncode == 0 and res.stdout.strip():
                title = res.stdout.strip().split("\n")[0]
        except Exception:
            pass

        return {
            "status": "success",
            "videoId": video_id,
            "title": title,
            "transcript": full_text,
            "language": language,
            "method": "youtube-transcript-api",
            "fetched_at": datetime.utcnow().isoformat() + "Z"
        }
    except Exception as api_error:
        return {
            "status": "error",
            "error_type": "no_transcript",
            "message": (
                f"Both methods failed.\n"
                f"yt-dlp: {(ytdlp_error or 'not attempted')[:300]}\n"
                f"youtube-transcript-api: {str(api_error)[:300]}"
            ),
            "videoId": video_id
        }


def main():
    if len(sys.argv) < 2:
        print(json.dumps({"status": "error", "message": "No URL provided"}))
        sys.exit(1)

    result = fetch_transcript(sys.argv[1])

    if result.get("status") == "success":
        video_id = result["videoId"]
        script_dir = os.path.dirname(os.path.abspath(__file__))
        workspace_dir = os.path.dirname(os.path.dirname(script_dir))
        cache_dir = os.path.join(workspace_dir, "transcripts", video_id)
        os.makedirs(cache_dir, exist_ok=True)

        with open(os.path.join(cache_dir, "transcript.json"), "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)

        with open(os.path.join(cache_dir, "metadata.json"), "w", encoding="utf-8") as f:
            json.dump({
                "videoId": video_id,
                "title": result["title"],
                "language": result["language"],
                "transcript_length": len(result["transcript"]),
                "method": result.get("method"),
                "fetched_at": result["fetched_at"]
            }, f, ensure_ascii=False, indent=2)

        print(json.dumps({
            "status": "success",
            "videoId": video_id,
            "title": result["title"],
            "language": result["language"],
            "transcript_length": len(result["transcript"]),
            "cache_dir": cache_dir,
            "message": "Transcript fetched and cached. Use read tool to load transcript.json for Q&A."
        }, ensure_ascii=False))
    else:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        sys.exit(1)


if __name__ == "__main__":
    main()