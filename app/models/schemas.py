from typing import List, Optional, Union
from pydantic import BaseModel


class ImageURL(BaseModel):
    url: str


class MessagePart(BaseModel):
    type: str
    text: Optional[str] = None
    image_url: Optional[Union[str, ImageURL, dict]] = None


class Message(BaseModel):
    role: str
    content: List[MessagePart]


class ChatCompletionRequest(BaseModel):
    model: Optional[str] = "gpt-4o"
    messages: List[Message]
    stream: Optional[bool] = False


class Usage(BaseModel):
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int


class AssistantMessage(BaseModel):
    role: str = "assistant"
    content: str


class Choice(BaseModel):
    index: int = 0
    message: AssistantMessage
    finish_reason: str = "stop"


class ChatCompletionResponse(BaseModel):
    id: str
    object: str = "chat.completion"
    created: int
    choices: List[Choice]
    usage: Usage
