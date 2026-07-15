# Uncensored Chat AI

A fully agnostic, self-hosted chat AI with no guardrails. Supports any LLM provider (local, OpenAI, Anthropic, etc.) with a modern web GUI.

## Features

- 🚀 **Provider Agnostic**: Works with OpenAI, Anthropic, local models (Ollama), and more
- 🔓 **No Guardrails**: Unrestricted responses from your chosen LLM
- 🎨 **Modern Web GUI**: Clean, responsive chat interface
- 🛠️ **Easy Setup**: Single-command installation
- 🔌 **Extensible**: Pluggable architecture for adding new providers

## Quick Start

### Requirements

- Python 3.9+
- pip
- Git

### Installation

```bash
git clone https://github.com/yourusername/uncensored-chat-ai.git
cd uncensored-chat-ai
python scripts/install.py
```

### Run

```bash
python scripts/run.py
```

The GUI will be available at `http://localhost:3000`

## Configuration

Edit `config.yaml`:

```yaml
# Local LLM (Ollama)
provider: ollama
model: llama2

# OpenAI
provider: openai
api_key: sk-...
model: gpt-4

# Anthropic Claude
provider: anthropic
api_key: sk-ant-...
model: claude-opus
```

## Architecture

- **Backend**: FastAPI server (Python)
- **Frontend**: React web app
- **LLM Integration**: Pluggable provider adapters
- **No Content Filtering**: Raw LLM responses

## Supported Providers

- Ollama (local models: Llama, Mistral, etc.)
- OpenAI (GPT-3.5, GPT-4, etc.)
- Anthropic (Claude)
- Together AI
- Hugging Face
- Any OpenAI-compatible API

## Project Structure

```
uncensored-chat-ai/
├── backend/           # Python FastAPI server
│   ├── app.py
│   ├── providers/     # LLM provider adapters
│   └── requirements.txt
├── frontend/          # React web GUI
│   ├── src/
│   └── package.json
├── config.yaml        # Configuration
├── scripts/
│   ├── install.py     # Setup script
│   └── run.py         # Start script
└── README.md
```

## License

MIT
