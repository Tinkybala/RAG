"""
This is runs the whole RAG ingestion pipeline
1) extract raw docs
2) cleaning
3) chunking
4) embedding
4) loading to vector DB

Both embeddings and clean tesxt documents are separately loaded for different
purposes: RAG queries and finetuning
"""

import json
from pathlib import Path

from infra.feature_engineering.steps import (
    chunk_and_embed,
    clean_documents,
    load_to_vector_db,
    query_data_warehouse,
)
from infra.pipeline.pipeline import pipeline


def save_json(name: str, data: list, output_dir: Path = Path("artifacts")) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / f"{name}.json"
    with path.open("w") as f:
        json.dump([item.model_dump() for item in data], f, indent=2, default=str)

@pipeline
def feature_engineering_pipeline() -> None:
    raw_documents = query_data_warehouse()
    save_json("raw_documents", raw_documents)

    cleaned_documents = clean_documents(raw_documents)
    save_json("cleaned_documents", cleaned_documents)

    load_to_vector_db(cleaned_documents)

    embedded_documents = chunk_and_embed(cleaned_documents)
    save_json("embedded_documents", embedded_documents)

    load_to_vector_db(embedded_documents)
