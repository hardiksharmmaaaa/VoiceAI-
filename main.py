from dotenv import load_dotenv
load_dotenv()

from livekit.agents import cli, WorkerOptions
from livekit_basic_agent import entrypoint

if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))