from typing import List
from typing import TypedDict


class GatewayState(TypedDict):

    user_input: str

    domains: List[str]

    safe: bool

    status: str

    domain: str

    intent: str

    confidence: float

    reason: str