
from app.data.document_store import documents

def get_all_docuemnts():
    return documents

def add_to_docuemnt(filename: str, description: str):
    new_docuemnt = {"id":len(documents) + 1, "filename": filename,"description":description}
    documents.append(new_docuemnt)
    return new_docuemnt
def get_document_by_id(id:int):
    return next((x for x in documents if x['id'] == id), None)
def delete_document_by_id(id:int):
    doc = get_document_by_id(id)
    if doc is None:
        return None
    return True
def update_document_by_id(id:int, filename: str, description: str):
    doc = get_document_by_id(id)
    if doc is None:
        return None
    doc["filename"] = filename
    doc["description"] = description
    return doc