from enum import Enum


class SupportingDocumentationTypesEnum(str, Enum):
    DOC = "doc"
    DOCX = "docx"
    JPEG = "jpeg"
    ODT = "odt"
    PDF = "pdf"
    PNG = "png"

    def __str__(self) -> str:
        return str(self.value)
