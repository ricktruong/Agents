import asyncio
from src.common.settings import validate_settings
from src.core.agent import run

async def app() -> None:
    # Validate the settings
    validate_settings()
    print("Settings validated successfully")
    
    # Run the agent
    await run()

def main() -> None:
    """Synchronous entry point for the application"""
    asyncio.run(app())

if __name__ == "__main__":
    asyncio.run(app())