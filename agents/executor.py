# agents/executor.py

from agents.registry import (
    AGENT_REGISTRY
)


def execute_agent(
    agent_name: str,
    query: str
):

    agent = AGENT_REGISTRY.get(
        agent_name
    )

    if not agent:

        return {
            "status":
            "UNKNOWN_AGENT",

            "message":
            f"{agent_name} not registered"
        }

    if not agent["implemented"]:

        return {
            "status":
            "NOT_IMPLEMENTED",

            "agent":
            agent_name,

            "message":
            (
                f"{agent_name} "
                "is registered "
                "but not implemented yet."
            )
        }

    return {
        "status":
        "SUCCESS",

        "agent":
        agent_name,

        "message":
        "Execution completed"
    }