"""
Context and Memory Management for Engineering Team
"""
from typing import List, Dict, Any
from datetime import datetime
from collections import deque
from pydantic import BaseModel
from config import config

class ContextItem(BaseModel):
    """Single context item"""
    timestamp: str
    agent: str
    content: str
    memory_type: str  # short_term, long_term

class ContextManager:
    """Manages context and memory across agents"""
    
    def __init__(self):
        """Initialize context manager"""
        self.short_term_memory: deque = deque(maxlen=config.memory.max_memory_items)
        self.long_term_memory: List[ContextItem] = []
        self.shared_context: Dict[str, Any] = {}
    
    def add_to_short_term(self, agent: str, content: str) -> None:
        """Add item to short-term memory"""
        item = ContextItem(
            timestamp=datetime.now().isoformat(),
            agent=agent,
            content=content,
            memory_type="short_term"
        )
        self.short_term_memory.append(item)
    
    def add_to_long_term(self, agent: str, content: str) -> None:
        """Add item to long-term memory"""
        item = ContextItem(
            timestamp=datetime.now().isoformat(),
            agent=agent,
            content=content,
            memory_type="long_term"
        )
        self.long_term_memory.append(item)
    
    def get_agent_context(self, agent: str, limit: int = 5) -> str:
        """Get context for a specific agent"""
        context = f"Context for {agent}:\n"
        context += "Recent interactions:\n"
        
        # Get from short-term memory
        relevant_items = [item for item in self.short_term_memory if item.agent == agent]
        for item in list(relevant_items)[-limit:]:
            context += f"- {item.content}\n"
        
        # Add shared context
        context += "\nShared Knowledge:\n"
        for key, value in self.shared_context.items():
            context += f"- {key}: {value}\n"
        
        return context
    
    def set_shared_context(self, key: str, value: Any) -> None:
        """Set shared context item"""
        self.shared_context[key] = value
    
    def get_shared_context(self, key: str = None) -> Any:
        """Get shared context"""
        if key:
            return self.shared_context.get(key)
        return self.shared_context
    
    def clear_short_term(self) -> None:
        """Clear short-term memory"""
        self.short_term_memory.clear()
    
    def get_memory_summary(self) -> Dict[str, Any]:
        """Get summary of current memory state"""
        return {
            "short_term_items": len(self.short_term_memory),
            "long_term_items": len(self.long_term_memory),
            "shared_keys": list(self.shared_context.keys())
        }

# Global context manager instance
context_manager = ContextManager()
