# Claude API Certification

Hands-on exercises for building with the [Claude API](https://docs.anthropic.com/) in Python. Each topic lives in a Jupyter notebook under `building_with_claude_api/`.

## Topics

- **request** — Messages API basics and chat
- **prompt_engineering** — Prompt design and evaluation utilities
- **prompt_eval** — Eval datasets and workflow
- **tool_usage** — Tool definitions, multi-turn tool loops, and batch tools
- **image_process** — Vision (images and PDFs)
- **file_api** — Files API, code execution, and container uploads
- **rag_and_agentic_search** — BM25 + vector retrieval and agentic search

## Setup

1. Create a virtual environment and install dependencies (e.g. `anthropic`, `python-dotenv`, `voyageai`, `watchdog` as needed per notebook).
2. Add a `.env` with `ANTHROPIC_API_KEY` and model names (`PRIMARY_MODEL`, etc.).
3. Open notebooks from the matching folder and run cells top to bottom.

Shared helpers: `building_with_claude_api/helpers/`.