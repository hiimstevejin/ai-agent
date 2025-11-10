from my_agent.config import load_environment
from my_agent.ingest import rebuild_index

if __name__ == "__main__":
    load_environment()
    rebuild_index()
