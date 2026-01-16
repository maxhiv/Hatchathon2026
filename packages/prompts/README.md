# Prompts Package

Vertex AI Gemini prompt templates and JSON schemas for structured outputs.

## Structure

- `templates/`: Prompt template files
- `schemas/`: JSON schemas for structured responses

## Prompts

### Ranking Prompt
Used by the score worker to evaluate and rank clip candidates.

### Copy Generation Prompt
Used to generate promotional text and hashtags.

## Usage

Load prompts in worker:
```python
from prompts import load_prompt
ranking_prompt = load_prompt('ranking')
```
