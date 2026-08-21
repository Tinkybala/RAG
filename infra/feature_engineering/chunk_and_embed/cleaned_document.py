

from infra.feature_engineering.OVM.vector import VectorBaseDocument
from infra.ODM.types import DataCategory


class CleanedDocument(VectorBaseDocument):
    content: str
    

class CleanedWebDocument(CleanedDocument):
    platform: str
    link: str

    class Config:
        name = "cleaned_website"
        category = DataCategory.WEBSITE
        use_vector_index = False


class CleanedRepoDocument(CleanedDocument):
    name: str
    link: str

    class Config:
        name = "cleaned_repositories"
        category = DataCategory.REPOSITORIES
        use_vector_index = False

class CleanedPDFDocument(CleanedDocument):
    name: str | None
    link: str

    class Config:
        name = "cleaned_pdf"
        category = DataCategory.PDF
        use_vector_index = False

