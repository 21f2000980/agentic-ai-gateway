from pydantic import BaseModel


class GuardrailResponse(BaseModel):

    safe: bool

    reason: str


class RouterResponse(BaseModel):

    status: str

    domain: str

    intent: str

    confidence: float

    reason: str