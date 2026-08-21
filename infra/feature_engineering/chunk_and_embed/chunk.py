from abc import ABC

from pydantic import UUID4, Field

from infra.feature_engineering.OVM.vector import VectorBaseDocument
from infra.ODM.types import DataCategory


class Chunk(VectorBaseDocument, ABC):
    content: str
    document_id: UUID4
    metadata: dict = Field(default_factory=dict)


class WebChunk(Chunk):
    link: str
    platform: str

    class Config:
        category = DataCategory.WEBSITE


class RepoChunk(Chunk):
    name: str
    link: str

    class Config:
        category = DataCategory.REPOSITORIES

class PDFChunk(Chunk):
    name: str | None
    link: str

    class Config:
        category = DataCategory.PDF