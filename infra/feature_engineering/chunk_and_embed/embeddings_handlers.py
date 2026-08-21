from abc import ABC, abstractmethod
from typing import cast

from infra.feature_engineering.chunk_and_embed.chunk import (
    Chunk,
    PDFChunk,
    RepoChunk,
    WebChunk,
)
from infra.feature_engineering.chunk_and_embed.embedded_chunk import (
    EmbeddedChunk,
    EmbeddedPDFChunk,
    EmbeddedRepoChunk,
    EmbeddedWebChunk,
)
from infra.feature_engineering.queries import EmbeddedQuery, Query
from models.embedding import EmbeddingModelSingleton

embedding_model = EmbeddingModelSingleton()


class EmbeddingDataHandler(ABC):
    """
    ABC for embedding data handlers.
    All data transformation logic for embedding is done here
    """

    def embed(self, data_model: Chunk) -> EmbeddedChunk:
        return self.embed_batch([data_model])[0]

    def embed_batch(self, data_model: list[Chunk]) -> list[EmbeddedChunk]:
        embedding_model_input = [data_model.content for data_model in data_model]
        embeddings = embedding_model(embedding_model_input, to_list=True)

        embedded_chunk = [
            self.map_model(data_model, cast(list[float], embedding))
            for data_model, embedding in zip(data_model, embeddings, strict=False)
        ]
        return embedded_chunk

    @abstractmethod
    def map_model(self, data_model: Chunk, embedding: list[float]) -> EmbeddedChunk:
        pass


class RepositoryEmbeddingHandler(EmbeddingDataHandler):
    def map_model(
        self, data_model: RepoChunk, embedding: list[float]
    ) -> EmbeddedRepoChunk:
        return EmbeddedRepoChunk(
            id=data_model.id,
            content=data_model.content,
            embedding=embedding,
            name=data_model.name,
            link=data_model.link,
            document_id=data_model.document_id,
            metadata={
                "embedding_model_id": embedding_model.model_id,
                "embedding_size": embedding_model.embedding_size,
                "max_input_length": embedding_model.max_input_length,
            },
        )


class QueryEmbeddingHandler(EmbeddingDataHandler):
    def map_model(self, data_model: Query, embedding: list[float]) -> EmbeddedQuery:
        return EmbeddedQuery(
            id=data_model.id,
            author_id=data_model.author_id,
            author_full_name=data_model.author_full_name,
            content=data_model.content,
            embedding=embedding,
            metadata={
                "embedding_model_id": embedding_model.model_id,
                "embedding_size": embedding_model.embedding_size,
                "max_input_length": embedding_model.max_input_length,
            },
        )


class WebEmbeddingHandler(EmbeddingDataHandler):
    def map_model(
        self, data_model: WebChunk, embedding: list[float]
    ) -> EmbeddedWebChunk:
        return EmbeddedWebChunk(
            id=data_model.id,
            content=data_model.content,
            embedding=embedding,
            platform=data_model.platform,
            link=data_model.link,
            document_id=data_model.document_id,
            metadata={
                "embedding_model_id": embedding_model.model_id,
                "embedding_size": embedding_model.embedding_size,
                "max_input_length": embedding_model.max_input_length,
            },
        )

class PDFEmbeddingHandler(EmbeddingDataHandler):
    def map_model(
        self, data_model: PDFChunk, embedding: list[float]
    ) -> EmbeddedPDFChunk:
        return EmbeddedPDFChunk(
            id=data_model.id,
            content=data_model.content,
            embedding=embedding,
            name=data_model.name,
            link=data_model.link,
            document_id=data_model.document_id,
            metadata={
                "embedding_model_id": embedding_model.model_id,
                "embedding_size": embedding_model.embedding_size,
                "max_input_length": embedding_model.max_input_length,
            },
        )
