from langchain_core.prompts import (
    ChatPromptTemplate
)

from prompts.guardrail_prompt import (
    GUARDRAIL_PROMPT
)

from prompts.router_prompt import (
    ROUTER_PROMPT
)

from models.schemas import (
    GuardrailResponse,
    RouterResponse
)

from utils.llm import get_model


def guardrail_node(state):

    model = get_model()

    chain = (
        ChatPromptTemplate.from_template(
            GUARDRAIL_PROMPT
        )
        |
        model.with_structured_output(
            GuardrailResponse
        )
    )

    result = chain.invoke(
        {
            "user_input":
            state["user_input"]
        }
    )

    if not result.safe:

        return {
            "safe": False,
            "status": "BLOCKED",
            "domain": "SECURITY_BLOCK",
            "intent": "security_violation",
            "confidence": 1.0,
            "reason": result.reason
        }

    return {
        "safe": True
    }


def router_node(state):

    model = get_model()

    chain = (
        ChatPromptTemplate.from_template(
            ROUTER_PROMPT
        )
        |
        model.with_structured_output(
            RouterResponse
        )
    )

    result = chain.invoke(
        {
            "user_input":
            state["user_input"],

            "domains":
            "\n".join(
                state["domains"]
            )
        }
    )

    return {
        "status":
        result.status,

        "domain":
        result.domain,

        "intent":
        result.intent,

        "confidence":
        round(
            result.confidence,
            2
        ),

        "reason":
        result.reason
    }