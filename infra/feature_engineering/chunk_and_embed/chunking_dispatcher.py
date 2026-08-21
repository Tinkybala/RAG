import logging

from infra.ODM.types import DataCategory
from infra.feature_engineering.chunk_and_embed.chunking_handlers import (
    ChunkingDataHandler,
    PDFChunkingHandler,
    RepoChunkingHandler,
    WebChunkingHandler,
)
from infra.feature_engineering.OVM.vector import VectorBaseDocument

logging.basicConfig(level=logging.INFO)


class ChunkingHandlerFactory:
    @staticmethod
    def create_handler(data_category: DataCategory) -> ChunkingDataHandler:
        if data_category == DataCategory.WEBSITE:
            return WebChunkingHandler()
        elif data_category == DataCategory.REPOSITORIES:
            return RepoChunkingHandler()
        elif data_category == DataCategory.PDF:
            return PDFChunkingHandler()
        else:
            logging.error("Unsupported data category: %r", data_category)
            raise ValueError("Unsupported data type")


class ChunkingDispatcher:
    chunking_factory = ChunkingHandlerFactory

    @classmethod
    def dispatch(cls, data_model: VectorBaseDocument) -> list[VectorBaseDocument]:
        data_category = data_model.Config.category
        handler = cls.chunking_factory.create_handler(data_category)
        chunk_models = handler.chunk(data_model)
        logging.info("Document chunked successfully")
        return chunk_models
