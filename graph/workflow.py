from langgraph.graph import (
    StateGraph,
    END
)

from graph.state import (
    GatewayState
)

from graph.nodes import (
    guardrail_node,
    router_node
)


def route_after_guardrail(
    state
):

    if state.get("safe"):

        return "router"

    return END


workflow = StateGraph(
    GatewayState
)

workflow.add_node(
    "guardrail",
    guardrail_node
)

workflow.add_node(
    "router",
    router_node
)

workflow.set_entry_point(
    "guardrail"
)

workflow.add_conditional_edges(
    "guardrail",
    route_after_guardrail
)

workflow.add_edge(
    "router",
    END
)

graph = workflow.compile()