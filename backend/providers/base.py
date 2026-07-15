from abc import ABC, abstractmethod
from typing import List, Dict

class BaseLLMProvider(ABC):
    """Base class for LLM providers"""
    
    def __init__(self, llm_config: Dict = None):
        self.llm_config = llm_config or {}
    
    @abstractmethod
    async def generate(self, messages: List[Dict], system_prompt: str = "") -> str:
        """Generate a response from the LLM"""
        pass
