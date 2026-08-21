import logging
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Annotated

from infra.ODM.documents import MongoDocument, PDFDocument, RepoDocument, WebDocument

logging.basicConfig(level=logging.INFO)


def query_data_warehouse() -> Annotated[list, "raw_documents"]:
    logging.info("Querying data warehouse for documents")
    results = fetch_all_data()
    documents = [doc for query_result in results.values() for doc in query_result]

    return documents


# multi-thread the data fetching across the document types
def fetch_all_data() -> dict[str, list[MongoDocument]]:
    with ThreadPoolExecutor() as executor:
        futures = {
            executor.submit(__fetch_articles): "website",
            executor.submit(__fetch_repositories): "repositories",
            executor.submit(__fetch_pdf): "pdf",
        }

        results = {}
        # this does not process the futures in order!
        # stuff in the loop will become "non-blocking"
        # although the loop itself is still blocking the execution of the function
        # (if somethings taking really long in the loop, the function will wait for
        # loop to complete)
        for future in as_completed(futures):
            query_name = futures[future]
            try:
                results[query_name] = future.result()
            except Exception:
                logging.exception(f"'{query_name}' fetch request failed")
                results[query_name] = []

        return results


def __fetch_articles() -> list[MongoDocument]:
    return WebDocument.bulk_find()


def __fetch_repositories() -> list[MongoDocument]:
    return RepoDocument.bulk_find()


def __fetch_pdf() -> list[MongoDocument]:
    return PDFDocument.bulk_find()


# def _get_metadata(documents: list[MongoDocument]) -> dict:
#     metadata = {
#         "num_documents": len(documents),
#     }
#     for document in documents:
#         collection = document.get_collection_name()
#         if collection not in metadata:
#             metadata[collection] = {}
#         if "authors" not in metadata[collection]:
#             metadata[collection]["authors"] = list()

#         metadata[collection]["num_documents"] = (
#             metadata[collection].get("num_documents", 0) + 1
#         )
#         metadata[collection]["authors"].append(document.author_full_name)

#     for value in metadata.values():
#         if isinstance(value, dict) and "authors" in value:
#             value["authors"] = list(set(value["authors"]))

#     return metadata
