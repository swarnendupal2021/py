
from fastapi import APIRouter,HTTPException
from app.schemas.document import DocumentResponse, DocumentUpdate,DocumentCreate
from app.services.document_service import (get_all_docuemnts,get_document_by_id,
update_document_by_id,
delete_document_by_id,
add_to_docuemnt)

router = APIRouter(
    prefix="/documents",
    tags=["documents"],
)

# GET all documents
@router.get("", response_model=list[DocumentResponse])
def get_documents():
    return get_all_docuemnts()

# GET document by ID

@router.get("/{document_id}",response_model=DocumentResponse)
def get_document_byid(document_id:int):
    document = get_document_by_id(document_id)
    if document is None:
        raise HTTPException(
        status_code=404,
        detail='Not found'
        )
    return document

#update document by id
@router.put('/{document_id}', response_model=DocumentResponse)
def update_document_byid(docuemnt_id:int,document_request:DocumentUpdate):
    document = update_document_by_id(id=docuemnt_id,filename=document_request.filename,
    description=document_request.description,
                                     )
    if document is None:
        raise HTTPException(
        status_code=404,
        detail='Not Updated'
        )
    return document

#delete document by id
@router.delete('/{document_id}',
    status_code=204)
def delete_document_byid(docuemnt_id:int):
    document = delete_document_by_id(id=docuemnt_id)

    if document is None:
        raise HTTPException(
        status_code=404,
        detail='Not Deleted'
        )
    return document
#create docuennt
@router.post('',response_model=DocumentResponse)
def add_document(docunent:DocumentCreate):
    return add_to_docuemnt(filename= docunent.filename,description=docunent.description)

