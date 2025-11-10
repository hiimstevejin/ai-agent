# my_agent/agent.py
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver

from .config import get_model, load_environment

# Import the prompt from the root
from .prompt import SYSTEM_PROMPT

# Import our modular components
from .tools import all_tools


def create_app():
    """Factory function to create the agent."""

    # 1. Load environment variables
    load_environment()

    # 2. Get the configured model
    model = get_model()

    # 3. Initialize checkpointer
    checkpointer = InMemorySaver()

    # 4. Create the agent
    agent = create_agent(
        model=model,
        system_prompt=SYSTEM_PROMPT,
        tools=all_tools,
        checkpointer=checkpointer,
    )
    return agent


# Create the agent instance that main.py will import
app = create_app()
