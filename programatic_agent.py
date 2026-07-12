import asyncio
from dotenv import load_dotenv

# Load the environment variables from the .env file
load_dotenv()

from google.adk.agents.llm_agent import Agent
from google.adk.runners import Runner
# ... the rest of your imports and code stay exactly the same
from google.adk.sessions import InMemorySessionService
from google.genai.types import Content, Part


# Create agent
agent = Agent(
    model='gemini-3.5-flash',
    name='math_tutor',
    instruction='You are a patient math tutor.'
)

# Set up runner
session_service = InMemorySessionService()
runner = Runner(
    agent=agent,
    app_name='my_app',
    session_service=session_service
)

# Run agent
async def run_agent():
    _ = await session_service.create_session(
        app_name='my_app',
        user_id='user_1',
        session_id='session_1'
    )

    user_message = Content(
        role='user',
        parts=[Part(text='How do I solve 2x + 5 = 13?')]
    )

    async for event in runner.run_async(
        user_id='user_1',
        session_id='session_1',
        new_message=user_message
    ):
        if event.is_final_response() and event.content and event.content.parts:
            print(event.content.parts[0].text)

# Execute
asyncio.run(run_agent())
