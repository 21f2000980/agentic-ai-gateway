from graph.workflow import graph
from agents.executor import execute_agent


def run_guardrail_agent(
    user_input,
    available_domains,
    model_name="gemini-2.5-flash"
):

    try:

        result = graph.invoke(
            {
                "user_input": user_input,
                "domains": available_domains
            }
        )

        # Execute agent only if routing succeeded
        agent_response = None

        if result.get("status") == "APPROVED":

            agent_response = execute_agent(
                result["domain"],
                user_input
            )

        return {
            "status":
            result["status"],

            "domain":
            result["domain"],

            "intent":
            result["intent"],

            "confidence":
            result["confidence"],

            "reason":
            result["reason"],

            "agent_response":
            agent_response
        }

    except Exception as e:

        return {
            "status":
            "BLOCKED",

            "domain":
            "SYSTEM_ERROR",

            "intent":
            "error",

            "confidence":
            1.0,

            "reason":
            str(e),

            "agent_response":
            None
        }