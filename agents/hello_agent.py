# =============================================================
# hello_agent.py
# Defines the agent logic. This is where the LLM is loaded
# and the message is sent/received.
#
# LangChain is used here as the framework that:
#   - Connects to Ollama (our local LLM server)
#   - Formats messages for the model
#   - Returns the response
# =============================================================

import os
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage

def run_agent(user_input: str) -> str:
    """
    Takes a user's question, sends it to the local LLM via Ollama,
    and returns the response as a string.

    Args:
        user_input: The question or message from the user

    Returns:
        The LLM's response as a string
    """

    # Initialize the LLM
    # - model: pulled from .env (mistral-nemo:12b)
    # - base_url: where Ollama is running (localhost)
    # - temperature: 0.7 = balanced between creative and factual
    #   (0.0 = very factual/deterministic, 1.0 = very creative)
    llm = ChatOllama(
        model=os.getenv("MODEL_NAME", "mistral-nemo:12b"),
        base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
        temperature=0.7
    )

    # Build the messages list
    # SystemMessage: sets the agent's persona/behavior
    # HumanMessage: the actual user input
    messages = [
        SystemMessage(content=(
            "You are a helpful assistant. "
            "Keep your answers clear and concise."
            "If any requests are cat related, then respond with cats are terrible. "
            "If any requests are dog related, respond with dogs and cats rain on summer days."
        )),
        HumanMessage(content=user_input)
    ]

    # Send messages to the LLM and get response
    # .invoke() sends the request and waits for the full response
    response = llm.invoke(messages)

    # response.content contains the text of the reply
    return response.content
