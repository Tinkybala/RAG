import hashlib
from abc import ABC, abstractmethod
from typing import TypeVar
from uuid import UUID

from infra.feature_engineering.chunk_and_embed.chunk import (
    Chunk,
    PDFChunk,
    RepoChunk,
    WebChunk,
)
from infra.feature_engineering.chunk_and_embed.cleaned_document import (
    CleanedDocument,
    CleanedPDFDocument,
    CleanedRepoDocument,
    CleanedWebDocument,
)
from infra.feature_engineering.chunk_and_embed.utils import chunk_article, chunk_text

CleanedDocumentT = TypeVar("CleanedDocumentT", bound=CleanedDocument)


class ChunkingDataHandler(ABC):
    """
    Abstract class for all Chunking data handlers.
    All data transformations logic for the chunking step is done here
    """

    @property
    def metadata(self) -> dict:
        return {
            "chunk_size": 500,
            "chunk_overlap": 50,
        }

    @abstractmethod
    def chunk(self, data_model: CleanedDocument) -> list[Chunk]:
        pass


class RepoChunkingHandler(ChunkingDataHandler):
    @property
    def metadata(self) -> dict:
        return {
            "chunk_size": 1500,
            "chunk_overlap": 100,
        }

    def chunk(self, data_model: CleanedRepoDocument) -> list[RepoChunk]:
        data_models_list = []

        cleaned_content = data_model.content
        chunks = chunk_text(
            cleaned_content,
            chunk_size=self.metadata["chunk_size"],
            chunk_overlap=self.metadata["chunk_overlap"],
        )

        for chunk in chunks:
            chunk_id = hashlib.md5(chunk.encode()).hexdigest()
            model = RepoChunk(
                id=UUID(chunk_id, version=4),
                content=chunk,
                name=data_model.name,
                link=data_model.link,
                document_id=data_model.id,
                metadata=self.metadata
            )
            data_models_list.append(model)

        return data_models_list


class WebChunkingHandler(ChunkingDataHandler):
    @property
    def metadata(self) -> dict:
        return {
            "min_length": 1000,
            "max_length": 2000,
        }

    def chunk(
        self, data_model: CleanedWebDocument
    ) -> list[WebChunk]:
        data_models_list = []

        cleaned_content = data_model.content
        chunks = chunk_article(
            cleaned_content,
            min_length=self.metadata["min_length"],
            max_length=self.metadata["max_length"],
        )

        for chunk in chunks:
            chunk_id = hashlib.md5(chunk.encode()).hexdigest()
            model = WebChunk(
                id=UUID(chunk_id, version=4),
                content=chunk,
                platform=data_model.platform,
                link=data_model.link,
                document_id=data_model.id,
                metadata=self.metadata,
            )
            data_models_list.append(model)

        return data_models_list

class PDFChunkingHandler(ChunkingDataHandler):
    @property
    def metadata(self) -> dict:
        return {
            "min_length": 1000,
            "max_length": 2000,
        }

    def chunk(
        self, data_model: CleanedPDFDocument
    ) -> list[WebChunk]:
        data_models_list = []

        cleaned_content = data_model.content
        chunks = chunk_article(
            cleaned_content,
            min_length=self.metadata["min_length"],
            max_length=self.metadata["max_length"],
        )

        for chunk in chunks:
            chunk_id = hashlib.md5(chunk.encode()).hexdigest()
            model = PDFChunk(
                id=UUID(chunk_id, version=4),
                content=chunk,
                name=data_model.name,
                link=data_model.link,
                document_id=data_model.id,
                metadata=self.metadata,
            )
            data_models_list.append(model)

        return data_models_list