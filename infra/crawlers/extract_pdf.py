import logging
from pathlib import Path

from tqdm import tqdm

from infra.crawlers.pdf import PDFCrawler

logging.basicConfig(level=logging.INFO)


def extract_pdf(pdf_paths: list[str]):
    logging.info(f"Starting to extract {len(pdf_paths)} document(s)")

    # metadata = {}
    successful_crawls = 0
    for doc in tqdm(pdf_paths):
        absolute_path = str(Path(doc).resolve())
        success = _extract_pdf(path=absolute_path)
        successful_crawls += success
        # _add_to_metadata(metadata, crawled_domain, success)

    logging.info(f"Successfully crawled {successful_crawls} / {len(pdf_paths)} links")


def _extract_pdf(path: str) -> bool:
    crawler = PDFCrawler()

    try:
        crawler.extract(link=path)
        return True
    except Exception as e:
        logging.warning(f"An error occured while extracting pdf: {e}")
        return False
