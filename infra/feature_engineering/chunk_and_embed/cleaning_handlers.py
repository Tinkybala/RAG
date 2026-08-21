from abc import ABC, abstractmethod

from infra.feature_engineering.chunk_and_embed.cleaned_document import (
    CleanedDocument,
    CleanedPDFDocument,
    CleanedRepoDocument,
    CleanedWebDocument,
)
from infra.feature_engineering.chunk_and_embed.utils import clean_text
from infra.ODM.documents import (
    Document,
    PDFDocument,
    RepoDocument,
    WebDocument,
)


class CleaningDataHandler(ABC):
    """
    Abstract class for all cleaning data handlers.
    All data transformations logic for the cleaning step is done here
    """

    @abstractmethod
    def clean(self, data_model: Document) -> CleanedDocument:
        pass


class WebCleaningHandler(CleaningDataHandler):
    def clean(self, data_model: WebDocument) -> CleanedWebDocument:
        valid_content = [content for content in data_model.content.values() if content]

        return CleanedWebDocument(
            id=data_model.id,
            content=clean_text(" #### ".join(valid_content)),
            platform=data_model.platform,
            link=data_model.link,
        )


class RepoCleaningHandler(CleaningDataHandler):
    def clean(self, data_model: RepoDocument) -> CleanedRepoDocument:
        return CleanedRepoDocument(
            id=data_model.id,
            content=clean_text(" #### ".join(data_model.content.values())),
            name=data_model.name,
            link=data_model.link,
        )

class PDFCleaningHandler(CleaningDataHandler):
    def clean(self, data_model: PDFDocument) -> CleanedPDFDocument:
        return CleanedPDFDocument(
            id=data_model.id,
            content=clean_text(" #### ".join(data_model.content.values())),
            name=data_model.content.get("Title"),
            link=data_model.path,
        )