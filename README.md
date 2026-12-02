# YouTube Summarizer

Summarize a YouTube transcript into chapters. A new chapter starts when the line says Chapter.

People look this up as `youtube summarizer github` when they want source code they can run, read, and change.

## Features

- Lines can carry a timestamp in brackets.
- Chapter lines start a new chapter.
- The summary is the first line of each chapter.
- A transcript with no chapter is rejected.

## Quick start

```bash
python youtube_summarizer.py
python test_youtube_summarizer.py
```

## Example

```python
from youtube_summarizer import chapters
print(chapters(["[0] Chapter: Intro", "[5] Hello"])[0]["title"])
```

## How it fits together

Fetch the transcript with your own tool, then chapters(). Link each timestamp back to the video.

## Limits

The summary does not watch the video. It uses the transcript text you provide.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
