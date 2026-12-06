
from pydantic import BaseModel, Field


class DocumentBase(BaseModel):
    filename: str = Field(
        min_length=1,
        max_length=255
    )
    description: str = Field(
        min_length=1,
        max_length=500
    )


class DocumentCreate(DocumentBase):
    pass


class DocumentUpdate(DocumentBase):
    pass


class DocumentResponse(DocumentBase):
    id: int
