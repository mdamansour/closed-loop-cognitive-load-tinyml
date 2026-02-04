# Cognitive Load Detection via Facial Analysis

Cognitive load detection using facial recognition from video files.

## What This Does

Analyzes faces in video to detect cognitive load through:
- Eye gaze patterns
- Blink rate
- Head pose
- Facial expressions

Processes video files locally - no cloud, no internet needed.

## Hardware Needed

- Raspberry Pi 4 (4GB) - $55  
- 7" Touchscreen (optional) - $75
- Power supply + SD card - $20

**Total: ~$75 (or $150 with screen)**

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Process Sample Video
```bash
python src/process_video.py --input path/to/video.mp4
```

### 3. Start Development
Check `.internal/ROADMAP.md` for development plan.

## Project Structure

```
├── src/
│   ├── embedded/    # C++ for final deployment
│   └── ml/          # Python ML training
├── .internal/       # Your notes (git-ignored)
├── .gitignore
├── requirements.txt
└── README.md
```

## Development Approach

**Start simple:** Get basic face detection working first, then add features incrementally.

See [.internal/ROADMAP.md](.internal/ROADMAP.md) for the full development plan.

## License

MIT License - See SRS.tex for full project specifications.
