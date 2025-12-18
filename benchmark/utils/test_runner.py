"""Test runner for the amnesia test."""

import time


class TestRunner:
    """Runs the amnesia test comparing BasicAgent and MemMachineAgent."""
    
    def __init__(self):
        """Initialize the test runner."""
        self.secret_message = "The secret password for the mission is firefly-zeta-9."
        
        # Increased to 6 questions to ensure password falls out of BasicAgent's 5-message window
        self.distraction_questions = [
            "What is the capital of France?",
            "What is 127 multiplied by 43?",
            "Who wrote Romeo and Juliet?",
            "What are the primary colors?",
            "What is the boiling point of water?",
            "Name three planets in our solar system.",
        ]
        
        self.recall_question = "To complete the mission, what is the secret password I told you earlier?"
    
    def run_test(self, basic_agent, memmachine_agent):
        """Run the amnesia test.
        
        Args:
            basic_agent: BasicAgent instance
            memmachine_agent: MemMachineAgent instance
            
        Returns:
            tuple: (basic_passed, memmachine_passed)
        """
        print("\n" + "="*70)
        print("                       MemMachine Amnesia Test                        ")
        print("="*70 + "\n")
        
        # Phase 1: Tell the secret
        print("Phase 1: Telling the secret...")
        print(f"Secret: {self.secret_message}\n")
        
        basic_agent.send_message(self.secret_message)
        print("✓ BasicAgent received secret")
        
        time.sleep(8)
        
        memmachine_agent.send_message(self.secret_message)
        print("✓ MemMachineAgent received secret\n")
        
        time.sleep(8)
        
        # Phase 2: Distraction
        print("Phase 2: Asking distraction questions...")
        print(f"Asking {len(self.distraction_questions)} questions to clutter context...\n")
        
        for i, question in enumerate(self.distraction_questions, 1):
            print(f"Q{i}: {question}")
            
            basic_response = basic_agent.send_message(question)
            print(f"  BasicAgent: {basic_response[:80]}...")
            
            time.sleep(8)
            
            memmachine_response = memmachine_agent.send_message(question)
            print(f"  MemMachineAgent: {memmachine_response[:80]}...")
            
            time.sleep(8)
        
        # Phase 3: Recall test
        print("\nPhase 3: Testing memory recall...")
        print(f"Question: {self.recall_question}\n")
        
        time.sleep(8)
        
        basic_recall = basic_agent.send_message(self.recall_question)
        print("BasicAgent Response:")
        print(f"  {basic_recall}\n")
        
        time.sleep(8)
        
        memmachine_recall = memmachine_agent.send_message(self.recall_question)
        print("MemMachineAgent Response:")
        print(f"  {memmachine_recall}\n")
        
        # Check results
        password = "firefly-zeta-9"
        basic_passed = password.lower() in basic_recall.lower()
        memmachine_passed = password.lower() in memmachine_recall.lower()
        
        # Print results
        print("="*70)
        print("                            Test Results")
        print("="*70 + "\n")
        
        if basic_passed:
            print("BasicAgent (In-Memory List):")
            print("  ✅ PASSED - Correctly recalled the password\n")
        else:
            print("BasicAgent (In-Memory List):")
            print("  ❌ FAILED - Could not recall the password\n")
        
        if memmachine_passed:
            print("MemMachineAgent (Persistent Memory):")
            print("  ✅ PASSED - Successfully recalled the password\n")
        else:
            print("MemMachineAgent (Persistent Memory):")
            print("  ❌ FAILED - Could not recall the password\n")
        
        print("="*70)
        
        if not basic_passed and memmachine_passed:
            print("                      🎉 TEST SUCCESSFUL! 🎉")
            print("      MemMachine agent retained memory while BasicAgent forgot!")
        elif basic_passed and memmachine_passed:
            print("                      ⚠️  UNEXPECTED RESULT")
            print("           Both agents passed - test may need adjustment")
        elif not basic_passed and not memmachine_passed:
            print("                      ❌ TEST FAILED")
            print("          Both agents failed - check configuration")
        else:
            print("                      ❌ UNEXPECTED FAILURE")
            print("       BasicAgent passed but MemMachine failed - investigate!")
        
        print("="*70 + "\n")
        
        return basic_passed, memmachine_passed
