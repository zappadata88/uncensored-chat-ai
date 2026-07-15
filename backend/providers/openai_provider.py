import httpx
from typing import List, Dict
from .base import BaseLLMProvider

class OpenAIProvider(BaseLLMProvider):
    """Provider for OpenAI API"""
    
    def __init__(self, api_key: str, model: str, llm_config: Dict = None):
        super().__init__(llm_config)
        self.api_key = api_key
        self.model = model
        self.api_url = "https://api.openai.com/v1/chat/completions"
    
    async def generate(self, messages: List[Dict], system_prompt: str = "") -> str:
        """Generate response using OpenAI"""
        
        # Prepare messages with system prompt
        formatted_messages = []
        if system_prompt:
            formatted_messages.append({
                "role": "system",
                "content": system_prompt
            })
        formatted_messages.extend(messages)
        
        async with httpx.AsyncClient() as client:
            response = await client.post(
                self.api_url,
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": self.model,
                    "messages": formatted_messages,
                    "temperature": self.llm_config.get('temperature', 0.7),
                    "max_tokens": self.llm_config.get('max_tokens', 2048),
                }
            )
            
            if response.status_code != 200:
                raise Exception(f"OpenAI error: {response.text}")
            
            result = response.json()
            return result['choices'][0]['message']['content']
