
from pydantic import (
    BaseModel,
    Field,
    field_validator,
    model_validator
)

class DocumentUploadRequest(BaseModel):

    filename: str
    file_type: str
    file_size: int = Field(gt=0, le=10 * 1024 * 1024)

    user_id: int = Field(gt=0)

    question: str = Field(min_length=5, max_length=500)

    tags: list[str] = []

    description: str | None = None

    @field_validator("filename")
    @classmethod
    def validate_filename(cls, value):

        value = value.strip()

        if not value:
            raise ValueError("Filename cannot be empty")

        if "/" in value or "\\" in value:
            raise ValueError("Filename must not contain a path")

        if not value.lower().endswith((".pdf", ".docx")):
            raise ValueError("Only PDF and DOCX are supported")

        return value

    @field_validator("file_type")
    @classmethod
    def validate_file_type(cls, value):

        value = value.lower()

        if value not in ["pdf", "docx"]:
            raise ValueError("Unsupported file type")

        return value

    @model_validator(mode="after")
    def validate_extension_matches_type(self):

        extension = self.filename.rsplit(".", 1)[-1].lower()

        if extension != self.file_type:
            raise ValueError("File type does not match filename")

        return self

class DocumentUploadResponse(BaseModel):

    document_id: int
    filename: str
    status: str
    message: str
    tags: list[str]

def upload_document(
    request: DocumentUploadRequest
) -> DocumentUploadResponse:

    return DocumentUploadResponse(
        document_id=1001,
        filename=request.filename,
        status="success",
        message="Document uploaded successfully",
        tags=request.tags
    )

if __name__ == "__main__":

    request = DocumentUploadRequest(
        filename="annual_report.pdf",
        file_type="pdf",
        file_size=2048000,
        user_id=101,
        question="Summarize this report",
        tags=["finance", "annual"]
    )

    response = upload_document(request)

    print("REQUEST:")
    print(request.model_dump())

    print("\nRESPONSE:")
    print(response.model_dump())