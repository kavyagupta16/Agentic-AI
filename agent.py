from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.websearch import WebSearchTools
from dotenv import load_dotenv

load_dotenv()


def build_agent():
    return Agent(
        model=Groq(id="openai/gpt-oss-120b"),
        tools=[WebSearchTools()],
        instructions="Always include sources",
        markdown=True,
        add_datetime_to_context=True
    )


agent = build_agent()

agent.print_response("what is tomorrow's date?")