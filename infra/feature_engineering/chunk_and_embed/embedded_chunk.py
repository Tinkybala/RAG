from abc import ABC
from typing import Self

from pydantic import UUID4, Field

from infra.feature_engineering.OVM.vector import VectorBaseDocument
from infra.ODM.types import DataCategory


class EmbeddedChunk(VectorBaseDocument, ABC):
    content: str
    embedding: list[float] | None
    document_id: UUID4
    metadata: dict = Field(default_factory=dict)

    @classmethod
    def to_context(cls, chunks: list[Self]) -> str:
        context = ""
        for i, chunk in enumerate(chunks):
            context += f"""
            Chunk {i + 1}:
            Type: {chunk.__class__.__name__}
            Content: {chunk.content}\n
            """

        return context


class EmbeddedWebChunk(EmbeddedChunk):
    link: str
    platform: str

    class Config:
        name = "embedded_website"
        category = DataCategory.WEBSITE
        use_vector_index = True


class EmbeddedRepoChunk(EmbeddedChunk):
    name: str
    link: str

    class Config:
        name = "embedded_repositories"
        category = DataCategory.REPOSITORIES
        use_vector_index = True


class EmbeddedPDFChunk(EmbeddedChunk):
    name: str | None
    link: str

    class Config:
        name = "embedded_pdf"
        category = DataCategory.PDF
        use_vector_index = True