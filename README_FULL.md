# Uncensored Chat AI

A fully agnostic, self-hosted chat AI with **no guardrails**. Build your own unrestricted AI assistant that works with any LLM provider.

## 🚀 Features

- **Provider Agnostic**: Seamlessly switch between Ollama, OpenAI, Anthropic, Together AI, and more
- **No Content Filtering**: Completely unrestricted LLM responses
- **Beautiful Web GUI**: Modern, responsive React interface
- **One-Command Install**: `bash install.sh` to get started
- **Extensible Architecture**: Easy to add new LLM providers
- **Conversation Memory**: Track and manage chat history
- **REST API**: Full HTTP API for programmatic access

## 📋 Requirements

- Python 3.9+
- Node.js 16+
- git
- (Optional) Ollama for local LLMs

## 🎯 Quick Start

```bash
# 1. Clone
git clone https://github.com/yourusername/uncensored-chat-ai.git
cd uncensored-chat-ai

# 2. Install
bash install.sh

# 3. Configure (edit config.yaml with your LLM)
nano config.yaml

# 4. Run
python3 scripts/run.py

# 5. Open browser
# http://localhost:3000
```

## 🔧 Configuration

### Using Ollama (Local, Free)

```yaml
provider: ollama
model: llama2
host: localhost
```

Then run: `ollama serve` in another terminal

### Using OpenAI

```yaml
provider: openai
api_key: sk-YOUR_KEY_HERE
model: gpt-4
```

### Using Anthropic

```yaml
provider: anthropic
api_key: sk-ant-YOUR_KEY_HERE
model: claude-opus
```

## 🌐 API Usage

### Send a Message

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Tell me a joke",
    "conversation_id": "user123"
  }'
```

### Get Conversation History

```bash
curl http://localhost:8000/conversations/user123
```

### API Documentation

Interactive docs available at: `http://localhost:8000/docs`

## 🏗️ Project Structure

```
uncensored-chat-ai/
├── backend/
│   ├── app.py                 # Main FastAPI application
│   ├── requirements.txt        # Python dependencies
│   └── providers/             # LLM provider adapters
│       ├── base.py
│       ├── ollama_provider.py
│       ├── openai_provider.py
│       └── anthropic_provider.py
├── frontend/
│   ├── src/
│   │   ├── App.jsx           # Main React component
│   │   ├── App.css           # Styling
│   │   └── main.jsx
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
├── config.yaml                # Configuration file
├── scripts/
│   ├── install.py
│   ├── run.py
│   └── ...
└── README.md
```

## ➕ Adding a New LLM Provider

1. Create `backend/providers/myprovider.py`:

```python
from .base import BaseLLMProvider

class MyProvider(BaseLLMProvider):
    def __init__(self, api_key: str, model: str, llm_config=None):
        super().__init__(llm_config)
        self.api_key = api_key
        self.model = model
    
    async def generate(self, messages, system_prompt=""):
        # Call your LLM API
        return "Response from my LLM"
```

2. Update `backend/app.py` to support it:

```python
elif provider_name == 'myprovider':
    return MyProvider(...)
```

3. Update `config.yaml`:

```yaml
provider: myprovider
api_key: your_key_here
model: your_model
```

## ⚠️ No Guardrails

**This system intentionally has NO safety filters, content policies, or guardrails.**

- The LLM will respond to any input without restrictions
- Responses are completely raw from the underlying model
- Users are fully responsible for ethical and legal use
- Use locally (Ollama) for maximum privacy

## 🔐 Privacy

- **Local LLMs (Ollama)**: Data stays on your machine
- **Cloud APIs**: Check provider's privacy policy
- No data is logged or stored by this application by default

## 🛠️ Development

### Run in Development Mode

```bash
# Terminal 1: Backend
cd backend
python3 -m uvicorn app:app --reload --port 8000

# Terminal 2: Frontend
cd frontend
npm run dev
```

### Build for Production

```bash
# Frontend
cd frontend
npm run build

# Backend with Gunicorn
cd backend
pip install gunicorn
gunicorn app:app --workers 4 --bind 0.0.0.0:8000
```

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| Backend won't connect to Ollama | Ensure `ollama serve` is running, check `host` in `config.yaml` |
| Port 3000 already in use | Change port in `frontend/vite.config.js` |
| Python dependencies fail | Try `pip install --upgrade pip` first |
| Node dependencies fail | Delete `node_modules` and `npm install` again |
| API returns 403/401 | Check API key in `config.yaml` |

## 📚 Examples

### JavaScript/Node.js

```javascript
const axios = require('axios');

const response = await axios.post('http://localhost:8000/chat', {
  message: 'Hello!',
  conversation_id: 'user123'
});

console.log(response.data.response);
```

### Python

```python
import requests

response = requests.post('http://localhost:8000/chat', json={
    'message': 'Hello!',
    'conversation_id': 'user123'
})

print(response.json()['response'])
```

### cURL

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Hello!","conversation_id":"user123"}'
```

## 📄 License

MIT License - See LICENSE file

## ⚖️ Disclaimer

This tool is provided for educational and research purposes. Users assume full responsibility for their use of this software and any consequences arising from its use. By using this software, you agree that:

- You understand it has no content restrictions
- You will use it legally and ethically
- The authors are not liable for misuse

## 💬 Contributing

Contributions welcome! Feel free to:
- Add new LLM providers
- Improve the UI
- Add features
- Fix bugs
- Improve documentation

## 📞 Support

Issues and feature requests: GitHub Issues

---

**Build unrestricted AI. Build responsibly.**
