import httpx
from typing import List, Dict
from .base import BaseLLMProvider

class OllamaProvider(BaseLLMProvider):
    """Provider for Ollama local models"""
    
    def __init__(self, host: str, model: str, llm_config: Dict = None):
        super().__init__(llm_config)
        self.host = host
        self.model = model
        self.api_url = f"http://{host}:11434/api/generate"
    
    async def generate(self, messages: List[Dict], system_prompt: str = "") -> str:
        """Generate response using Ollama"""
        
        # Format messages into prompt
        prompt = ""
        if system_prompt:
            prompt += f"System: {system_prompt}\n\n"
        
        for msg in messages:
            role = msg.get('role', 'user').capitalize()
            content = msg.get('content', '')
            prompt += f"{role}: {content}\n"
        
        prompt += "Assistant: "
        
        # Call Ollama API
        async with httpx.AsyncClient() as client:
            response = await client.post(
                self.api_url,
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False,
                    "temperature": self.llm_config.get('temperature', 0.7),
                }
            )
            
            if response.status_code != 200:
                raise Exception(f"Ollama error: {response.text}")
            
            result = response.json()
            return result.get('response', '')
