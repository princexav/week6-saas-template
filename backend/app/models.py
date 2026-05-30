from pydantic import BaseModel, Field


class AgentQueryRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=4000)


class AgentQueryResponse(BaseModel):
    answer: str
    sources: list[str]
    model: str


class CheckoutResponse(BaseModel):
    url: str
