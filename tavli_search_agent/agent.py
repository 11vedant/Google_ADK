from google.adk.agents.llm_agent import Agent
from google.adk.tools.langchain_tool import LangchainTool
from langchain_tavily import TavilySearch

tavily_search = LangchainTool(
    TavilySearch(
        max_results=5,
        topic="general",
    ),
    name="tavily_search",
)
root_agent = Agent(
    model="gemini-2.5-flash",
    name="root_agent",
    description="A helpful assistant for user questions.",
    instruction="Answer user questions to the best of your knowledge.",
    tools=[tavily_search],
)
