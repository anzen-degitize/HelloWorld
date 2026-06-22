# =============================================================
# HelloWorldAgent - main.py
# Entry point for the agent. Starts a simple conversation loop
# where the user can ask questions answered by a local LLM
# running via Ollama.
# =============================================================

import os
from dotenv import load_dotenv
from agents.hello_agent import run_agent

# Load environment variables from .env file
load_dotenv()

def main():
    print("=" * 50)
    print("  HelloWorld Agent - Powered by Ollama")
    print(f"  Model: {os.getenv('MODEL_NAME')}")
    print("  Type 'exit' to quit")
    print("=" * 50)
    print()

    # Simple conversation loop
    while True:
        # Get input from user
        user_input = input("You: ").strip()

        # Exit condition
        if user_input.lower() in ["exit", "quit", "q"]:
            print("Agent: Goodbye!")
            break

        # Skip empty input
        if not user_input:
            continue

        # Send to agent and print response
        response = run_agent(user_input)
        print(f"\nAgent: {response}\n")

if __name__ == "__main__":
    main()