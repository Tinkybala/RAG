import logging

from infra.feature_engineering.chunk_and_embed.cleaning_handlers import (
    CleaningDataHandler,
    PDFCleaningHandler,
    RepoCleaningHandler,
    WebCleaningHandler,
)
from infra.feature_engineering.OVM.vector import VectorBaseDocument
from infra.ODM.base_document import MongoDocument
from infra.ODM.types import DataCategory

logging.basicConfig(level=logging.INFO)


class CleaningHandlerFactory:
    @staticmethod
    def create_handler(data_category: DataCategory) -> CleaningDataHandler:
        if data_category == DataCategory.WEBSITE:
            return WebCleaningHandler()
        elif data_category == DataCategory.REPOSITORIES:
            return RepoCleaningHandler()
        elif data_category == DataCategory.PDF:
            return PDFCleaningHandler()
        else:
            raise ValueError("Unsupported data type")


class CleaningDispatcher:
    cleaning_factory = CleaningHandlerFactory

    @classmethod
    def dispatch(cls, data_model: MongoDocument) -> VectorBaseDocument:
        data_category = DataCategory(data_model.get_collection_name())
        handler = cls.cleaning_factory.create_handler(data_category)
        clean_model = handler.clean(data_model)

        logging.info("data cleaned successfully.")
        return clean_model
