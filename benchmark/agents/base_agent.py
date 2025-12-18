"""Base agent interface."""

from abc import ABC, abstractmethod


class BaseAgent(ABC):
    """Abstract base class for agents."""
    
    def __init__(self, name, llm_client):
        """Initialize the agent.
        
        Args:
            name: Agent name
            llm_client: LLM client instance
        """
        self.name = name
        self.llm_client = llm_client
        self.conversation_history = []
    
    @abstractmethod
    def send_message(self, message):
        """Send a message and get a response.
        
        Args:
            message: User message
            
        Returns:
            str: Agent's response
        """
        pass
    
    @abstractmethod
    def reset(self):
        """Reset the agent's conversation history."""
        pass
