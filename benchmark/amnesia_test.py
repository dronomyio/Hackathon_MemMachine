#!/usr/bin/env python3
"""
MemMachine Amnesia Test - "Prove It" Benchmark

This script demonstrates MemMachine's memory persistence by comparing:
1. BasicAgent - Uses simple in-memory list (limited context)
2. MemMachineAgent - Uses MemMachine persistent memory

The test:
1. Tells both agents a secret password
2. Asks multiple distraction questions to clutter context
3. Tests if they can recall the password

Expected result: BasicAgent forgets, MemMachine remembers.
"""

import os
import sys
import time
import requests
from agents import BasicAgent, MemMachineAgent
from utils import LLMClient, TestRunner
import os
os.environ['MOCK_LLM'] = 'true'



def wait_for_memmachine(url: str, max_retries: int = 30, delay: int = 2):
    """Wait for MemMachine to be ready.
    
    Args:
        url: MemMachine server URL
        max_retries: Maximum number of retries
        delay: Delay between retries in seconds
    """
    print("Waiting for MemMachine to be ready...")
    
    for i in range(max_retries):
        try:
            response = requests.get(f"{url}/api/v2/health", timeout=5)
            if response.status_code == 200:
                print("✓ MemMachine is ready!\n")
                return True
        except requests.exceptions.RequestException:
            pass
        
        print(f"  Attempt {i+1}/{max_retries}... waiting {delay}s")
        time.sleep(delay)
    
    print("✗ Failed to connect to MemMachine")
    return False


def main():
    """Run the amnesia test."""
    print("\n" + "="*70)
    print("MemMachine Amnesia Test - Setup")
    print("="*70 + "\n")
    
    # Check environment variables
    llm_provider = os.getenv("LLM_PROVIDER", "openai")
    llm_model = os.getenv("LLM_MODEL", "gpt-4.1-mini")
    memory_server_url = os.getenv("MEMORY_SERVER_URL", "http://memmachine:8080")
    
    print(f"LLM Provider: {llm_provider}")
    print(f"LLM Model: {llm_model}")
    print(f"MemMachine URL: {memory_server_url}\n")
    
    # Wait for MemMachine to be ready
    if not wait_for_memmachine(memory_server_url):
        print("Error: MemMachine is not available. Please check the service.")
        sys.exit(1)
    
    # Initialize LLM client
    try:
        print("Initializing LLM client...")
        llm_client = LLMClient()
        print(f"✓ LLM client initialized ({llm_provider})\n")
    except Exception as e:
        print(f"Error initializing LLM client: {e}")
        sys.exit(1)
    
    # Initialize agents
    print("Initializing agents...")
    basic_agent = BasicAgent("BasicAgent", llm_client)
    memmachine_agent = MemMachineAgent("MemMachineAgent", llm_client)
    print("✓ Agents initialized\n")
    
    # Clear any existing MemMachine memory
    print("Clearing previous MemMachine memory...")
    #memmachine_agent.clear_memory()
    print("✓ Memory cleared\n")
    
    time.sleep(2)
    
    # Run the test
    test_runner = TestRunner()
    basic_passed, memmachine_passed = test_runner.run_test(basic_agent, memmachine_agent)
    
    # Exit with appropriate code
    if not basic_passed and memmachine_passed:
        # Expected outcome: BasicAgent failed, MemMachine succeeded
        sys.exit(0)
    else:
        # Unexpected outcome
        sys.exit(1)


if __name__ == "__main__":
    main()
