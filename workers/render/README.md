# Render Worker

Celery worker for video composition and rendering using Remotion.

## Features

- Remotion-based video composition
- Customizable templates and styles
- Batch rendering support

## Usage

```bash
pip install -r requirements.txt
celery -A worker worker --loglevel=info
```

## Tasks

- `render.compose`: Render video with template and styling
