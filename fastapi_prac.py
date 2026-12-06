from fastapi import FastAPI

app = FastAPI()

@app.post(
    "/documents",
    response_model=DocumentUploadResponse
)
def upload_document_api(
    request: DocumentUploadRequest
):

    return upload_document(request)