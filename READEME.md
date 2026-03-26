# LLaMA AI Conversation Simulator

This project simulates a conversation between two **LLMs** — `LLaMA` and `Gemma` — using **Ollama** locally. The two AIs are instructed to chat naturally like humans, maintaining short and engaging responses.

---

## Features

- Simulates a conversation between two AI agents.
- Uses a system prompt to guide natural human-like dialogue.
- Short and concise responses (1–3 sentences).
- Prevents AI from mentioning itself or giving explanations.
- Runs locally with **Ollama**.
- Uses **uv** for fast package management.

---

## Requirements

- Python 3.10+
- [Ollama](https://ollama.com/) (local LLM runtime)
- [uv](https://uv.now.sh/) (Python package manager)
- [OpenAI Python SDK](https://pypi.org/project/openai/)
- Visual Studio Code or Jupyter Notebook (for Markdown rendering)

---

## Setup

1. **Clone the repository**
```bash
git clone https://github.com/your-username/llama-ai-chat.git
cd llama-ai-chat
```

2. **Create a virtual environment with uv**
```bash
uv venv .venv
source .venv/bin/activate  # macOS/Linux
.venv\Scripts\activate     # Windows
```


3. **Install dependency**
```bash
uv pip install openai
```

3. **Start program**
```bash
uv run main.py
```