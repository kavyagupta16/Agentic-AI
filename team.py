from agno.agent import Agent
from agno.models.google import Gemini
from agno.team import Team
from dotenv import load_dotenv

load_dotenv()

eng_agent = Agent(name="English Agent", role="You answer questions in English.")
chi_agent = Agent(name="Chinese Agent", role="You answer questions in Chinese.")
hindi_agent = Agent(name="Hindi Agent", role="You answer questions in Hindi.")

team_leader = Team(
    name="Multilingual Agent Team",
    description=(
        "A team of agents that must each respond to the query in their own language. "
        "Do not route to just one agent. Output the responses of all agents."
    ),
    members=[eng_agent, chi_agent, hindi_agent],
    model=Gemini(id="gemini-3.8-flash"),
    delegate_to_all_members=True,
    markdown=True,
    show_members_responses=True,
)

team_leader.print_response("What is the capital of India?")