# main.py
import uuid

from langchain_core.runnables import RunnableConfig

# Import the fully assembled agent and the context schema
from my_agent.agent import app


def main():
    """Runs the agent in an interactive loop."""

    # --- Conversation Setup ---
    # We define one thread_id for this entire session.
    # This ensures all your messages are part of the same conversation.
    thread_id = str(uuid.uuid4())
    print(f"Starting new session with Thread ID: {thread_id}")

    # Create the config object once
    config: RunnableConfig = {"configurable": {"thread_id": thread_id}}

    # --- Interactive Loop ---
    while True:
        try:
            # 1. Get user input
            message_content = input("You: ")

            # 2. Check for exit command
            if message_content.lower() in ["q", "exit"]:
                print("Exiting chat...")
                break

            # 3. Create the message list
            messages = [{"role": "user", "content": message_content}]

            # 4. Invoke the agent
            response = app.invoke(
                {"messages": messages},  # type: ignore
                config=config,
            )

            # --- Extract Final Assistant Message ---
            msgs = response.get("messages", [])
            if not msgs:
                assistant_message = ""
            else:
                last = msgs[-1]
                assistant_message = getattr(last, "content", str(last))

            print(f"\nAgent: {assistant_message}\n")

        except EOFError:
            # Handle Ctrl+D (end of file)
            print("\nExiting chat...")
            break
        except KeyboardInterrupt:
            # Handle Ctrl+C (interrupt)
            print("\nExiting chat...")
            break


if __name__ == "__main__":
    main()
