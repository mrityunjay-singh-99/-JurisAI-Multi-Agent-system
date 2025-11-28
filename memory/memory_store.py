# app/memory/memory_store.py

from typing import Dict, Any, List
from datetime import datetime, timedelta, timezone
import asyncio
import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
handler = logging.StreamHandler()
formatter = logging.Formatter("[%(asctime)s] [%(levelname)s] %(message)s")
handler.setFormatter(formatter)
logger.addHandler(handler)


class MemoryStore:
    """Async-safe in-memory store for agent context and conversation history with TTL."""

    def __init__(self, default_ttl_seconds: int = 3600):
        """
        :param default_ttl_seconds: Default time-to-live for stored context in seconds
        """
        self.store: Dict[str, Dict[str, Any]] = {}
        self.lock = asyncio.Lock()
        self.default_ttl = timedelta(seconds=default_ttl_seconds)

    async def save_context(self, agent_id: str, context: Dict[str, Any]) -> None:
        """Save or update agent context."""
        async with self.lock:
            if agent_id not in self.store:
                self.store[agent_id] = {
                    "context": context,
                    "conversation": [],
                    "timestamp": datetime.now(timezone.utc)
                }
            else:
                self.store[agent_id]["context"] = context
                self.store[agent_id]["timestamp"] = datetime.now(timezone.utc)
            logger.info(f"[Memory] Context saved for agent '{agent_id}'")

    async def add_message(self, agent_id: str, role: str, message: str) -> None:
        """
        Add a conversation message.
        :param role: 'user' or 'agent'
        """
        async with self.lock:
            if agent_id not in self.store:
                self.store[agent_id] = {
                    "context": {},
                    "conversation": [],
                    "timestamp": datetime.now(timezone.utc)
                }
            self.store[agent_id]["conversation"].append({
                "role": role,
                "message": message,
                "timestamp": datetime.now(timezone.utc)
            })
            self.store[agent_id]["timestamp"] = datetime.now(timezone.utc)
            logger.info(f"[Memory] Message added for agent '{agent_id}': {role} -> {message}")

    async def load_context(self, agent_id: str) -> Dict[str, Any]:
        """Load an agent's context. Returns empty dict if not found or expired."""
        async with self.lock:
            data = self.store.get(agent_id)
            if not data:
                logger.info(f"[Memory] No context found for agent '{agent_id}'")
                return {}

            if datetime.utcnow() - data["timestamp"] > self.default_ttl:
                logger.info(f"[Memory] Context expired for agent '{agent_id}'")
                del self.store[agent_id]
                return {}

            logger.info(f"[Memory] Context loaded for agent '{agent_id}'")
            return data["context"]

    async def load_conversation(self, agent_id: str) -> List[Dict[str, Any]]:
        """Load conversation history for an agent."""
        async with self.lock:
            data = self.store.get(agent_id)
            if not data:
                logger.info(f"[Memory] No conversation found for agent '{agent_id}'")
                return []

            if datetime.now(timezone.utc) - data["timestamp"] > self.default_ttl:
                logger.info(f"[Memory] Conversation expired for agent '{agent_id}'")
                del self.store[agent_id]
                return []

            logger.info(f"[Memory] Conversation loaded for agent '{agent_id}'")
            return data["conversation"]

    async def clear_context(self, agent_id: str) -> None:
        """Clear an agent's context and conversation."""
        async with self.lock:
            if agent_id in self.store:
                del self.store[agent_id]
                logger.info(f"[Memory] Context and conversation cleared for agent '{agent_id}'")
            else:
                logger.info(f"[Memory] No context to clear for agent '{agent_id}'")

    async def clear_expired_contexts(self) -> None:
        """Clear all contexts and conversations that have expired TTL."""
        async with self.lock:
            now = datetime.now(timezone.utc)
            expired_agents = [
                agent_id for agent_id, data in self.store.items()
                if now - data["timestamp"] > self.default_ttl
            ]
            for agent_id in expired_agents:
                del self.store[agent_id]
                logger.info(f"[Memory] Expired context and conversation cleared for agent '{agent_id}'")

