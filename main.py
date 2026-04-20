"""AgentOS app without a database, ready for GitHub Codespaces."""

from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.os import AgentOS
from agno.team import Team
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.workflow.step import Step
from agno.workflow.workflow import Workflow

# ---------------------------------------------------------------------------
# Agent
# ---------------------------------------------------------------------------

research_agent = Agent(
    id="research-agent",
    name="Research Agent",
    model=OpenAIChat(id="gpt-5.4"),
    tools=[DuckDuckGoTools()],
    instructions=[
        "Search the web for accurate, recent information.",
        "Cite sources inline with links.",
    ],
    markdown=True,
)

writer_agent = Agent(
    id="writer-agent",
    name="Writer Agent",
    model=OpenAIChat(id="gpt-5.4"),
    instructions=[
        "Turn the research into a concise, well-structured article.",
        "Keep the tone clear and factual.",
    ],
    markdown=True,
)

# ---------------------------------------------------------------------------
# Team
# ---------------------------------------------------------------------------

content_team = Team(
    id="content-team",
    name="Content Team",
    model=OpenAIChat(id="gpt-5.4"),
    members=[research_agent, writer_agent],
    instructions=[
        "Coordinate the research and writing agents to produce an article.",
        "Return the final article to the user.",
    ],
    markdown=True,
)

# ---------------------------------------------------------------------------
# Workflow
# ---------------------------------------------------------------------------

content_workflow = Workflow(
    id="content-workflow",
    name="Content Workflow",
    description="Research a topic, then write an article about it.",
    steps=[
        Step(name="research", description="Research the topic", agent=research_agent),
        Step(name="write", description="Write the article", agent=writer_agent),
    ],
)

# ---------------------------------------------------------------------------
# AgentOS
# ---------------------------------------------------------------------------

agent_os = AgentOS(
    description="AgentOS with an agent, team and workflow (no database).",
    agents=[research_agent, writer_agent],
    teams=[content_team],
    workflows=[content_workflow],
)
app = agent_os.get_app()


if __name__ == "__main__":
    """Run your AgentOS.

    Visit http://localhost:7777/config to see the available apps.
    """
    agent_os.serve(app="main:app", host="0.0.0.0", port=7777, reload=True)
