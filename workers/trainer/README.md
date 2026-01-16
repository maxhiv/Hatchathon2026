# Trainer Worker

Celery worker for training custom ML ranking models from user feedback.

## Features

- Learning from thumbs up/down feedback
- XGBoost-based ranker training
- Model versioning and persistence

## Usage

```bash
pip install -r requirements.txt
celery -A worker worker --loglevel=info
```

## Tasks

- `trainer.train`: Train ranking model from feedback
