"""Basic agent with simple in-memory list."""

from .base_agent import BaseAgent


class BasicAgent(BaseAgent):
    """Agent with simple in-memory conversation history (limited context)."""
    
    def __init__(self, name, llm_client):
        """Initialize the basic agent.
        
        Args:
            name: Agent name
            llm_client: LLM client instance
        """
        super().__init__(name, llm_client)
        self.max_context = 5  # Only keep last 5 messages
    
    def send_message(self, message):
        """Send a message and get a response.
        
        Args:
            message: User message
            
        Returns:
            str: Agent's response
        """
        # Add user message to history
        self.conversation_history.append({
            "role": "user",
            "content": message
        })
        
        # Keep only recent messages (simulate limited context)
        recent_messages = self.conversation_history[-self.max_context:]
        
        # Get LLM response
        try:
            response = self.llm_client.chat(
                messages=recent_messages,
                system_prompt="You are a helpful assistant.",
                temperature=0.7,
                max_tokens=200
            )
        except Exception as e:
            print(f"Warning: LLM error: {e}")
            response = "I understand."
        
        # Add assistant response to history
        self.conversation_history.append({
            "role": "assistant",
            "content": response
        })
        
        return response
    
    def reset(self):
        """Reset the agent's conversation history."""
        self.conversation_history = []
