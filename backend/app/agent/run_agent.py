from dataclasses import dataclass


@dataclass
class AgentResult:
    answer: str
    sources: list[str]
    model: str


async def run_capstone_agent(prompt: str, user_id: str, model: str) -> AgentResult:
    """Replace this placeholder with the Week 5 capstone agent."""
    return AgentResult(
        answer=(
            "This is the Week 6 template agent response. Replace "
            "`run_capstone_agent` with your Week 5 Python agent."
        ),
        sources=["backend/app/agent/run_agent.py"],
        model=model,
    )
