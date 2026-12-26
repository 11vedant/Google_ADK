from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLlm

root_agent = Agent(
    model=LiteLlm(model="groq/openai/gpt-oss-20b"),
    name="root_agent",
    description="A helpful assistant for user questions.",
    instruction=(
        "Answer user questions accurately. "
        "State clearly when you are unsure or need current information."
    ),
)