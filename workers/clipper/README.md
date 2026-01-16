# Clipper Worker

Celery worker for extracting video clips and converting to vertical format.

## Features

- FFmpeg-based video extraction
- Automatic vertical format cropping (9:16)
- Google Cloud Storage integration

## Usage

```bash
pip install -r requirements.txt
# Ensure FFmpeg is installed: apt-get install ffmpeg
celery -A worker worker --loglevel=info
```

## Tasks

- `clipper.extract`: Extract and crop video segment
