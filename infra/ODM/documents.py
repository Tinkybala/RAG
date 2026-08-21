from infra.ODM.base_document import MongoDocument

from .types import DataCategory


class Document(MongoDocument):
    content: dict

class PDFDocument(Document):
    path: str

    class Settings:
        name = DataCategory.PDF


class WebDocument(Document):
    link: str
    platform: str

    class Settings:
        name = DataCategory.WEBSITE


class RepoDocument(Document):
    name: str
    link: str

    class Settings:
        name = DataCategory.REPOSITORIES
