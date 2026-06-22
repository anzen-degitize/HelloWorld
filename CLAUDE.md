# HelloWorldAgent - Claude Code Context

## Project Overview
A foundational HelloWorld agent project used to learn and establish patterns
for future agent development. Serves as a reference implementation for all
subsequent agent projects.

## Purpose
- Learn LangChain + Ollama agent patterns
- Establish project structure conventions
- Deployable to Ubuntu AI server via Docker

## Tech Stack
- **Language:** Python 3.12
- **Agent Framework:** LangChain + LangChain-Ollama
- **LLM:** Ollama (local) - mistral-nemo:12b
- **Environment:** python-dotenv for config management
- **Future:** LangGraph for multi-agent workflows

## Project Structure
```
HelloWorldAgent/
  agents/           # Agent logic lives here
    __init__.py     # Makes agents a Python package
    hello_agent.py  # Core agent - LLM interaction logic
  .env              # Local config - never commit to Git
  .gitignore        # Excludes .env, .venv, __pycache__
  main.py           # Entry point - conversation loop
  CLAUDE.md         # This file - Claude Code context
  README.md         # Project documentation
  requirements.txt  # Python dependencies
```

## Coding Conventions
- All functions must have docstrings explaining purpose, args, and return values
- Inline comments required for any non-obvious logic
- Environment variables loaded from .env via python-dotenv - never hardcode values
- Agent logic stays in agents/ folder - main.py is entry point only
- New agents get their own file in agents/ folder (e.g. agents/research_agent.py)

## Environment Variables (.env)
```
OLLAMA_BASE_URL=http://localhost:11434
MODEL_NAME=mistral-nemo:12b
```

## Running the Project
```bash
# Ensure Ollama is running (starts automatically on this machine)
python main.py
```

## Key Patterns to Follow
- LLM is initialized inside the function, not at module level
- Messages always include a SystemMessage (persona) + HumanMessage (user input)
- Use llm.invoke(messages) for single-turn, llm.stream() for streaming responses
- Temperature 0.7 default - lower for factual tasks, higher for creative

## Deployment Target
- **Development:** Windows 10 Pro, RTX 3090 Ti, this machine
- **Production:** Ubuntu server, 2x RTX 3090, runs via Docker
- Docker support to be added - maintain docker-compose.yml when ready

## Future Enhancements Planned
- Add LangGraph for stateful multi-turn conversations
- Add memory so agent remembers conversation history
- Dockerize for deployment to Ubuntu AI server
- Use as base pattern for Physical AI News Agent project

## Developer Notes
- This is a learning project - prioritize readable, well-commented code over brevity
- When adding features, explain what each new component does and why
- Flag anything that will need to change when moving to production/Docker
