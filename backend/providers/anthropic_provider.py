import httpx
from typing import List, Dict
from .base import BaseLLMProvider

class AnthropicProvider(BaseLLMProvider):
    """Provider for Anthropic Claude API"""
    
    def __init__(self, api_key: str, model: str, llm_config: Dict = None):
        super().__init__(llm_config)
        self.api_key = api_key
        self.model = model
        self.api_url = "https://api.anthropic.com/v1/messages"
    
    async def generate(self, messages: List[Dict], system_prompt: str = "") -> str:
        """Generate response using Anthropic Claude"""
        
        async with httpx.AsyncClient() as client:
            response = await client.post(
                self.api_url,
                headers={
                    "x-api-key": self.api_key,
                    "anthropic-version": "2023-06-01",
                    "content-type": "application/json"
                },
                json={
                    "model": self.model,
                    "max_tokens": self.llm_config.get('max_tokens', 2048),
                    "system": system_prompt,
                    "messages": messages,
                }
            )
            
            if response.status_code != 200:
                raise Exception(f"Anthropic error: {response.text}")
            
            result = response.json()
            return result['content'][0]['text']
