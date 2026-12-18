from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.websearch import WebSearchTools
from agno.tools.yfinance import YFinanceTools
from dotenv import load_dotenv

load_dotenv()


def build_agent():
    return Agent(
        model=Gemini(id="gemini-3.8-flash"),
        tools=[YFinanceTools(), WebSearchTools()],
        markdown=True,
        add_datetime_to_context=True,
        description="You are an investment analyst that researches stock prices, analyst recommendations, and stock fundamentals.",
        instructions=["Format your response using markdown and use tables to display data where possible."],
        debug_mode=True,
    )


agent = build_agent()

agent.print_response("Share the NVDA stock price and analyst recommendations")