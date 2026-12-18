from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.websearch import WebSearchTools
from dotenv import load_dotenv
from agno.db.sqlite import SqliteDb
from rich.pretty import pprint

load_dotenv()

db = SqliteDb(db_file="memory.db")
db.clear_memories()

def build_agent():
    return Agent(
        db=db,
        model=Groq(id="openai/gpt-oss-120b"),
        tools=[WebSearchTools()],
        instructions="Always include sources",
        markdown=True,
        add_datetime_to_context=True,
        add_history_to_context=True,
    )


agent = build_agent()

user_id = "rahul@gmail.com"
agent.print_response("I am Rahul & I am a Data Analyst.", user_id=user_id)
agent.print_response("who am I?", user_id=user_id)

memories = agent.get_user_memories(
    user_id=user_id
)

print("MEMORIES: ")
pprint(memories)