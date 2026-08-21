import logging
from urllib.parse import urlparse

from langchain_community.document_loaders import AsyncHtmlLoader
from langchain_community.document_transformers.html2text import Html2TextTransformer

from infra.ODM.documents import WebDocument

from .base_crawler import BaseCrawler

logging.basicConfig(level=logging.INFO)


class CustomArticleCrawler(BaseCrawler):
    model = WebDocument

    def extract(self, link: str, **kwargs) -> None:
        old_model = self.model.find(link=link)
        if old_model is not None:
            logging.info(f"Article already exists in the database: {link}")
            return
        logging.info(f"Starting crawling article: {link}")

        loader = AsyncHtmlLoader([link])
        docs = loader.load()

        html2text = Html2TextTransformer()
        docs_transformed = html2text.transform_documents(docs)
        doc_transformed = docs_transformed[0]

        content = {
            "Title": doc_transformed.metadata.get("title"),
            "Subtitle": doc_transformed.metadata.get("description"),
            "Content": doc_transformed.page_content,
            "language": doc_transformed.metadata.get("language"),
        }

        parsed_url = urlparse(link)
        platform = parsed_url.netloc
        instance = self.model(content=content, link=link, platform=platform)
        instance.save()

        logging.info(f"Finished scrapping custom article: {link}")
