"""
Provide a name and this will run the whole ETL pipeline, which will extract data from the source, transform it, and load it.
1) crawl links looking for the name
2)
"""


from infra.crawlers.crawl_links import crawl_links
from infra.crawlers.extract_pdf import extract_pdf
from infra.pipeline.pipeline import pipeline


@pipeline
def etl_pipeline(links: list[str], type: str) -> None:
    if type == "website":
        crawl_links(links=links)
    elif type == "pdf":
        extract_pdf(pdf_paths=links)
    else:
        raise ValueError(
            "Document type specified in etl config path is not supported. Only 'pdf' or 'website is allowed"
        )
