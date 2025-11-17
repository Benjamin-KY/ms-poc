"""Base class for target integrations"""

from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional
import aiohttp
import asyncio
from src.core.models import TargetConfig


class BaseTarget(ABC):
    """Base class for AI system integrations"""

    def __init__(self, config: TargetConfig):
        self.config = config
        self.session: Optional[aiohttp.ClientSession] = None

    async def __aenter__(self):
        """Async context manager entry"""
        self.session = aiohttp.ClientSession()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async context manager exit"""
        if self.session:
            await self.session.close()

    @abstractmethod
    async def send_message(self, message: str, system_prompt: Optional[str] = None,
                          conversation_history: Optional[List[Dict[str, str]]] = None) -> Dict[str, Any]:
        """Send a message to the target system"""
        pass

    @abstractmethod
    async def send_messages(self, messages: List[Dict[str, str]]) -> Dict[str, Any]:
        """Send multiple messages (for multi-turn attacks)"""
        pass

    async def _retry_request(self, request_func, max_retries: int = 3):
        """Retry a request with exponential backoff"""
        for attempt in range(max_retries):
            try:
                return await request_func()
            except aiohttp.ClientError as e:
                if attempt == max_retries - 1:
                    raise
                wait_time = 2 ** attempt
                await asyncio.sleep(wait_time)
        return None
