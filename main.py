import os

from browser_use import Agent, Browser
from browser_use import ChatGoogle  # ChatGoogle(model='gemini-3-flash-preview')
from dotenv import load_dotenv
import asyncio

load_dotenv()


async def main():
    browser = Browser(
        use_cloud=True,  # Use a stealth browser on Browser Use Cloud
    )

    agent = Agent(
        task="Find the number of stars of the browser-use repo",
        llm=ChatGoogle(
            model="gemini-3-flash-preview",
            api_key=os.getenv("GEMINI_API_KEY"),
        ),
        # llm=ChatAnthropic(model='claude-sonnet-4-6'),
        browser=browser,
    )
    await agent.run()


if __name__ == "__main__":
    asyncio.run(main())
