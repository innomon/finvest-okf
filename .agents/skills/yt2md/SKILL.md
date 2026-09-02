---
name: yt2md
description: Extract transcript from a YouTube video, generate a detailed summary, and save it as an OKF-compliant markdown file in the scratch/ directory.
---

# YouTube Video to Markdown Slash Command (/yt2md)

This skill automates the extraction of transcripts and metadata from a YouTube video, generates an exhaustive structured summary, and saves the formatted OKF-compliant note into the `scratch/` directory.

## When to Activate

Activate this skill when the user runs the `/yt2md` command, or requests to transcribe and summarize a YouTube video and save it into the `scratch/` folder.

---

## Inputs & Pre-flight Checks

The skill requires two pieces of information:
1. **YouTube Video URL or Video ID** (e.g., `https://youtu.be/J6Fy-5Ptpcc` or `J6Fy-5Ptpcc`).
2. **Output Filename** in `scratch/` (e.g., `scratch/cvv-ola-02.md` or `cvv-ola-02.md`).

### Parameter Validation
- If **YouTube URL** is missing: Ask the user to provide the YouTube video URL.
- If **Output Filename** is missing: Ask the user to provide a target filename for `scratch/`.

---

## Execution Procedure

### Step 1: Extract Metadata & Check Subtitles
Run `yt-dlp` to dump video metadata and check for existing subtitles:

```bash
yt-dlp --dump-json "<YOUTUBE_URL>" > /tmp/yt_metadata.json
yt-dlp --list-subs "<YOUTUBE_URL>"
```

Extract the following from `/tmp/yt_metadata.json`:
- Video Title
- Uploader / Channel Name
- Duration
- Video Description

---

### Step 2: Extract Transcript

#### Option A: Native Subtitles (Fast Path)
If `yt-dlp --list-subs` shows available subtitles or auto-captions:
```bash
yt-dlp --write-auto-sub --skip-download --sub-lang "en.*,hi.*" --sub-format vtt -o "/tmp/yt_subtitles" "<YOUTUBE_URL>"
```
Parse the `.vtt` file to extract plain transcript text.

#### Option B: Audio Download & Whisper Transcription (Fallback Path)
If no native subtitles exist:
1. Download low-bitrate audio (Format `139` or `249`):
   ```bash
   yt-dlp -f 139 -o "/tmp/yt_audio.m4a" "<YOUTUBE_URL>"
   ```
2. Transcribe using Whisper:
   ```bash
   /home/innomon/.local/bin/whisper /tmp/yt_audio.m4a --model tiny --output_dir /tmp --output_format txt
   ```
3. The resulting transcript will be at `/tmp/yt_audio.txt`.

---

### Step 3: Analyze & Summarize Content

Analyze the full transcript to extract:
- **Core Thesis & Overview**: Main topic, speaker background, and purpose of the talk.
- **Etymology & Definitions**: Key terms defined in the video.
- **Taxonomy & Categorization**: Enumerated lists, classifications, or frameworks mentioned.
- **Textual, Historical & Archaeological Evidences**: Quotations, primary texts, historical anecdotes, artifacts, or textual citations.
- **Thematic Breakdown**: Detailed section-by-section breakdown of the lecture/discussion.

---

### Step 4: Format OKF Media Note & Save

Format the content into an OKF-compliant markdown file (using concept type `Media Note` per [taxonomy.md](/taxonomy.md)):

```markdown
---
type: Media Note
title: "<VIDEO_TITLE>"
description: "<BRIEF_DESCRIPTION>"
tags: [<TAG_1>, <TAG_2>, <TAG_3>]
---

# <VIDEO_TITLE>

**Source**: [<VIDEO_TITLE>](<YOUTUBE_URL>)  
**Channel / Speaker**: <UPLOADER>  
**Duration**: <DURATION_FORMATTED>

---

## 1. Executive Summary & Core Concepts

<Key insights and overview>

---

## 2. Key Themes & Detailed Breakdown

### A. <Theme 1>
- Details and textual citations...

### B. <Theme 2>
- Details and textual citations...

---

## 3. Key Takeaways & Conclusion

<Summary of conclusions>
```

Save the compiled document to `scratch/<FILENAME>.md`.

---

### Step 5: Cleanup & Confirmation

1. Clean up temporary files in `/tmp` (`/tmp/yt_metadata.json`, `/tmp/yt_subtitles*`, `/tmp/yt_audio.m4a`, `/tmp/yt_audio.txt`).
2. Confirm to the user that the file has been created, providing a link to `/scratch/<FILENAME>.md`.
