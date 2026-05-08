from pydantic import BaseModel


class FeedbackCreate(BaseModel):
    doctor_id: int
    title: str
    rating: int
    status: str
    text: str
    word_count: int


class FeedbackResponse(
    FeedbackCreate
):
    id: int

    class Config:
        from_attributes = True