from pydantic import (BaseModel, ConfigDict, ValidationError,
                      field_validator, Field, model_validator)


class PydanticPrac(BaseModel):

    #model_config = ConfigDict(strict=True)
    filename:str
    extension:str = Field(
    min_length=1,
    max_length=255,
    pattern=r"^.*\.(pdf|docx)$"
)
    size:int = Field(gt=0,lt=10^1024*1024)
    userId:int = Field(gt=0)
    tags: list[str] = []
    description:None | str = None
    question:str = Field(min_length=1,max_length=100)
    @field_validator("filename")
    @classmethod
    def fileNameValidate(cls, value):
        allowed_extensions = [".pdf", ".docx"]
        special_char = ["~","!","#","$","%"]
        if not value.strip():
            raise ValueError("Empty filename")
        if not value.lower().endswith(tuple(allowed_extensions)):
           #endswith() accepts either: #- A single string. #- A tuple of strings.
            raise ValueError("Only PDF and DOCX files are supported")
        if value.startswith(tuple(special_char)):
            raise ValueError("Invalid file name")
        return value

    @model_validator(mode="after")
    def field_extension_validate(self):
        if not self.filename.lower().endswith(self.extension):
            raise ValueError("Invalid file extension")
        return self

try:
    documentCls = PydanticPrac(
    filename="test.pdf", #make empty to get fileNameValidate error
        extension=".pdf",
        size="121212", #enable strick checking to enable int only
        userId=101,
        tags=['nyle','john'],
        question="hellow world"
    )

    print(documentCls)
    print(documentCls.filename)
    print(documentCls.size)
    print(documentCls.tags)
    #print(documentCls)
    print(documentCls.model_dump()) #model_dump() converts your Pydantic object into a regular Python dictionary.
except ValidationError as e:
    print (e)
