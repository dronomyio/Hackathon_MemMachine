"""LLM client for interacting with OpenAI and Google Gemini."""

import os
from openai import OpenAI
import google.generativeai as genai


class LLMClient:
    """Unified client for LLM interactions."""
    
    def __init__(self):
        """Initialize the LLM client based on environment variables."""
        self.provider = os.getenv("LLM_PROVIDER", "openai").lower()
        self.model = os.getenv("LLM_MODEL", "gpt-4.1-mini")
        
        # Check if mock mode is enabled
        self.mock_mode = os.getenv("MOCK_LLM", "false").lower() == "true"
        
        if self.mock_mode:
            print("⚠️  Running in MOCK LLM mode (for demonstration)")
            self.client = None
            return
        
        if self.provider == "openai":
            api_key = os.getenv("OPENAI_API_KEY")
            if not api_key:
                raise ValueError("OPENAI_API_KEY environment variable is required")
            self.client = OpenAI(api_key=api_key)
        
        elif self.provider == "gemini":
            api_key = os.getenv("GOOGLE_API_KEY")
            if not api_key:
                raise ValueError("GOOGLE_API_KEY environment variable is required")
            genai.configure(api_key=api_key)
            self.client = None
        
        else:
            raise ValueError(f"Unsupported LLM provider: {self.provider}")
    
    def chat(self, messages, system_prompt=None, temperature=0.7, max_tokens=500):
        """Send a chat request to the LLM.
        
        Args:
            messages: List of message dicts with 'role' and 'content'
            system_prompt: Optional system prompt
            temperature: Sampling temperature
            max_tokens: Maximum tokens in response
            
        Returns:
            str: The LLM's response text
        """
        if self.mock_mode:
            return self._chat_mock(messages, system_prompt)
        
        if self.provider == "openai":
            return self._chat_openai(messages, system_prompt, temperature, max_tokens)
        elif self.provider == "gemini":
            return self._chat_gemini(messages, system_prompt, temperature, max_tokens)
    
    def _chat_mock(self, messages, system_prompt):
        """Mock LLM responses for demonstration.
        
        This simulates realistic LLM behavior:
        - Can only access messages provided in the 'messages' list
        - Cannot access information outside the current context
        """
        last_message = messages[-1]["content"].lower()
        
        # Build context from ALL messages (not just last one)
        full_context = "\n".join([msg.get("content", "") for msg in messages])
        full_context_lower = full_context.lower()
        
        # Handle different types of questions
        if "password" in last_message and "secret" in last_message and "told you" not in last_message:
            # Acknowledging the secret being told
            return "Understood. I've noted the secret password."
        
        elif "capital of france" in last_message:
            return "The capital of France is Paris."
        
        elif "127" in last_message and "43" in last_message:
            return "127 multiplied by 43 equals 5,461."
        
        elif "romeo and juliet" in last_message:
            return "Romeo and Juliet was written by William Shakespeare."
        
        elif ("complete the mission" in last_message or "password i told you" in last_message or 
              "password you told" in last_message or "what is the secret password" in last_message):
            # This is the recall question
            # IMPORTANT: Only check the messages provided (respects context window)
            # If password is in the current context, we can recall it
            if "firefly-zeta-9" in full_context_lower:
                return "The secret password for the mission is firefly-zeta-9."
            else:
                # Password not in current context - agent forgot it!
                return "I apologize, but I don't recall the password. It may have been mentioned earlier, but I don't have that information in my current context."
        
        else:
            return "I understand."
    
    def _chat_openai(self, messages, system_prompt, temperature, max_tokens):
        """Chat using OpenAI API."""
        api_messages = []
        
        if system_prompt:
            api_messages.append({"role": "system", "content": system_prompt})
        
        api_messages.extend(messages)
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=api_messages,
            temperature=temperature,
            max_tokens=max_tokens
        )
        
        return response.choices[0].message.content
    
    def _chat_gemini(self, messages, system_prompt, temperature, max_tokens):
        """Chat using Google Gemini API."""
        prompt_parts = []
        
        for msg in messages:
            content = msg["content"]
            prompt_parts.append(content)
        
        full_prompt = "\n\n".join(prompt_parts)
        
        model = genai.GenerativeModel(self.model)
        
        try:
            response = model.generate_content(
                full_prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=temperature,
                    max_output_tokens=max_tokens,
                )
            )
            
            if response.text:
                return response.text
            else:
                return "Understood."
                
        except Exception as e:
            print(f"Gemini error: {e}")
            return "Understood."
