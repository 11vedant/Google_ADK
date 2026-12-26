from google.adk.agents.llm_agent import Agent
from google.adk.code_executors import BuiltInCodeExecutor

root_agent = Agent(
    model="gemini-3.5-flash-lite",
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction=(
        'Answer user questions to the best of your knowledge. If the user asks for code or asks a question that benefits from running code, write Python code, execute it using the built-in code executor, and explain the result to the user.'
    ),
    code_executor=BuiltInCodeExecutor(),
)