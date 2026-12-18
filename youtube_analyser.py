
from textwrap import dedent
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.youtube import YouTubeTools

load_dotenv()

def build_youtube_agent():
    return Agent(
        name="YouTube Agent",
        model=Groq(id="openai/gpt-oss-120b"),
        tools=[YouTubeTools()],
        instructions=dedent("""\
            You are an expert YouTube content analyst.

            Follow these steps:
            1. Video Overview
            - Check video length and metadata.
            - Identify video type.
            - Note content structure.

            2. Timestamp Creation
            - Create meaningful timestamps.
            - Highlight major topic transitions.
            - Format: [start_time, end_time, detailed_summary].

            3. Content Organization
            - Group related segments.
            - Identify main themes.
            - Track topic progression.

            Quality Guidelines:
            - Verify timestamp accuracy.
            - Avoid timestamp hallucination.
            - Ensure comprehensive coverage.
        """),
        add_datetime_to_context=True,
        markdown=True,
    )

# Create the agent
youtube_agent = build_youtube_agent()

# Analyze the video
youtube_agent.print_response(
    "Analyze this video: https://www.youtube.com/watch?v=ChYnYM0txRk",
    stream=True,
)
