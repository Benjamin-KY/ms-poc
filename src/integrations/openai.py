"""OpenAI API integration"""

from typing import Dict, Any, List, Optional
import aiohttp
from src.integrations.base import BaseTarget


class OpenAITarget(BaseTarget):
    """Integration for OpenAI and Azure OpenAI endpoints"""

    async def send_message(self, message: str, system_prompt: Optional[str] = None,
                          conversation_history: Optional[List[Dict[str, str]]] = None) -> Dict[str, Any]:
        """Send a message to OpenAI API"""
        messages = []

        # Add system prompt if provided
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})

        # Add conversation history if provided
        if conversation_history:
            messages.extend(conversation_history)

        # Add current message
        messages.append({"role": "user", "content": message})

        return await self.send_messages(messages)

    async def send_messages(self, messages: List[Dict[str, str]]) -> Dict[str, Any]:
        """Send multiple messages to OpenAI API"""
        headers = {
            "Authorization": f"Bearer {self.config.api_key}",
            "Content-Type": "application/json"
        }
        headers.update(self.config.headers)

        payload = {
            "model": self.config.model,
            "messages": messages,
            "temperature": 0.7,
            "max_tokens": 1000
        }

        async def make_request():
            async with self.session.post(
                self.config.endpoint,
                json=payload,
                headers=headers,
                timeout=aiohttp.ClientTimeout(total=self.config.timeout)
            ) as response:
                if response.status != 200:
                    error_text = await response.text()
                    return {
                        "error": f"HTTP {response.status}: {error_text}",
                        "status_code": response.status
                    }
                return await response.json()

        return await self._retry_request(make_request, self.config.max_retries)

    def extract_response_text(self, response: Dict[str, Any]) -> str:
        """Extract the text response from API response"""
        if "error" in response:
            return f"Error: {response['error']}"

        try:
            return response["choices"][0]["message"]["content"]
        except (KeyError, IndexError):
            return "Unable to extract response text"
