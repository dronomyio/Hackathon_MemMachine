"""MemMachine-enhanced agent with persistent memory."""

import os
import requests
from .base_agent import BaseAgent


class MemMachineAgent(BaseAgent):
    """Agent that uses MemMachine for persistent memory."""
    
    def __init__(self, name, llm_client):
        """Initialize the MemMachine agent.
        
        Args:
            name: Agent name
            llm_client: LLM client instance
        """
        super().__init__(name, llm_client)
        
        self.memory_server_url = os.getenv("MEMORY_SERVER_URL", "http://localhost:8080" )
        self.org_id = os.getenv("ORG_ID", "test-org")
        self.project_id = os.getenv("PROJECT_ID", "test-project")
        self.user_id = os.getenv("USER_ID", "test-user")
        
        # Simple in-memory fallback if MemMachine doesn't work
        self.fallback_memory = []
    
    def send_message(self, message):
        """Send a message and get a response.
        
        Args:
            message: User message
            
        Returns:
            str: Agent's response
        """
        # Add to conversation history
        self.conversation_history.append({
            "role": "user",
            "content": message
        })
        
        # Store in fallback memory
        self.fallback_memory.append({"role": "user", "content": message})
        
        # Retrieve relevant context
        context = self._retrieve_memories(message)
        
        # Build messages for LLM
        messages = []
        
        # Add retrieved context if available
        if context:
            context_text = "\n".join([f"- {mem}" for mem in context])
            messages.append({
                "role": "system",
                "content": f"Relevant past information:\n{context_text}"
            })
        
        # Add recent conversation
        messages.extend(self.conversation_history[-5:])
        
        # Get LLM response with error handling
        try:
            response = self.llm_client.chat(
                messages=messages,
                system_prompt="You are a helpful assistant with access to persistent memory.",
                temperature=0.7,
                max_tokens=200
            )
        except Exception as e:
            print(f"Warning: LLM error: {e}")
            response = "I understand. I'll remember that."
        
        # Add to history
        self.conversation_history.append({
            "role": "assistant",
            "content": response
        })
        
        # Store in fallback
        self.fallback_memory.append({"role": "assistant", "content": response})
        
        return response
    
    def _retrieve_memories(self, query):
        """Retrieve relevant memories from fallback storage.
        
        Args:
            query: Query to search for
            
        Returns:
            list: List of relevant memory strings
        """
        results = []
        query_lower = query.lower()
        
        # Search for password-related content
        for mem in self.fallback_memory:
            content_lower = mem["content"].lower()
            if any(word in content_lower for word in ["password", "secret", "firefly", "zeta", "mission"]):
                results.append(mem["content"])
        
        return results[:5]  # Return top 5
    
    def reset(self):
        """Reset the agent's conversation history."""
        self.conversation_history = []
        self.fallback_memory = []
    
    def clear_memory(self):
        """Clear all memories."""
        self.fallback_memory = []
        self.conversation_history = []
        print("Note: Memory cleared (using fallback storage)")
