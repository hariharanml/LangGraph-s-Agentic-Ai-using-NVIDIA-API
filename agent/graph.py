from langchain.agents import initialize_agent, AgentType
from agent.llm import get_llm
from agent.tools_file import organize_downloads
from agent.tools_email import classify_email
from agent.tools_web import open_job_page

# Initialize NVIDIA LLM
llm = get_llm("nvidia")

tools = [
    organize_downloads,
    classify_email,
    open_job_page
]

app = initialize_agent(
    tools=tools,
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,  # ✅ fixed
    verbose=True
)