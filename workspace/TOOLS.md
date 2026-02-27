<!-- # Tool Usage Notes

## exec tool
Used to run the transcript fetcher Python script.
Command pattern:
  python3 ~/.openclaw/workspace/skills/youtube-summarizer/fetch_transcript.py "<url>"

The script outputs JSON to stdout. Parse the JSON to get transcript data.
Always run from the workspace directory.
Always use the full absolute path to the script.

## read tool
Used to read cached transcript files:
  ~/.openclaw/workspace/transcripts/<videoId>/transcript.json
  ~/.openclaw/workspace/transcripts/<videoId>/metadata.json

Read metadata.json first to confirm the video is cached.
Read transcript.json when you need to answer Q&A.

## write tool
Used to write transcript cache files after fetching.
Write to: ~/.openclaw/workspace/transcripts/<videoId>/
Create the directory path first if it doesn't exist (use exec with mkdir -p).

## grep via exec
For very long transcripts, use grep to find relevant sections before loading the full file:
  grep -i -n "keyword" ~/.openclaw/workspace/transcripts/<videoId>/transcript.json

This reduces context window usage when answering targeted Q&A.

## Security Note
Only run these specific commands. Do not run arbitrary shell commands. -->

# Tool Usage Notes

## exec tool
Used to run the transcript fetcher Python script.
Always use the Python executable inside the virtual environment to ensure dependencies are found.
Command pattern (Windows):
`exec: .\skills\youtube-summarizer\venv\Scripts\python.exe .\skills\youtube-summarizer\fetch_transcript.py "<url>"`

## read tool
Used to read cached transcript files:
`transcripts/<videoId>/transcript.json`
`transcripts/<videoId>/metadata.json`