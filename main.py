import os

from browser_use import Agent, Browser
from browser_use import ChatGoogle  # ChatGoogle(model='gemini-3-flash-preview')
from dotenv import load_dotenv
import asyncio

load_dotenv()


async def main():

    resume_path = os.path.abspath("resume.pdf")
    cover_letter_path = os.path.abspath("cover_letter.pdf")
    job_url = "https://boards.greenhouse.io/example/jobs/12345"

    task_instructions = f"""
    Navigate to the job application page at: {job_url}
    
    Fill out the job application form with the following details:
    - First Name: Jane
    - Last Name: Doe
    - Email: jane.doe@example.com
    - Phone: 123-456-7890
    - LinkedIn: https://linkedin.com/in/janedoe
    
    When you encounter the Resume upload field, use the file located exactly here:
    {resume_path}
    
    When you encounter the Cover Letter upload field, use the file located exactly here:
    {cover_letter_path}
    
    Click the final 'Submit Application' button. 
    Wait for the confirmation page to load, then return a summary of the success message.
    """

    browser = Browser(
        use_cloud=True,  # Use a stealth browser on Browser Use Cloud
    )

    agent = Agent(
        task=task_instructions,
        llm=ChatGoogle(
            model="gemini-3-flash-preview",
            api_key=os.getenv("GEMINI_API_KEY"),
        ),
        # llm=ChatAnthropic(model='claude-sonnet-4-6'),
        browser=browser,
    )
    await agent.run()
    print(result)


if __name__ == "__main__":
    asyncio.run(main())
