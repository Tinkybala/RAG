import logging

import fitz
from docling.document_converter import DocumentConverter

from infra.ODM.documents import PDFDocument

from .base_crawler import BaseCrawler

logging.basicConfig(level=logging.INFO)


class PDFCrawler(BaseCrawler):
    model = PDFDocument

    def extract(self, link: str, **kwargs) -> None:
        """
        link is the path to the pdf file.
        """
        old_model = self.model.find(link=link)
        if old_model is not None:
            logging.info(f"PDF already exists in the database: {link}")
            return
        logging.info(f"Converting PDF to markdown: {link}")

        docling_converter = DocumentConverter()
        result = docling_converter.convert(link)
        markdown = result.document.export_to_markdown()

        # Extract pdf metadata
        doc = fitz.open(link)
        metadata = doc.metadata

        content = {
            "Title": metadata.get("title"),
            "Content": markdown,
        }

        instance = self.model(
            content=content,
            path=link,
        )
        instance.save()

        logging.info(f"Finished adding PDF -> markdown to mongoDB: {link}")
