"""
Runs the retrieval pipeline including query expansion, self-query (metadata filtering),
vectorDB search and reranking
"""

import logging

from retrieval.context_retriever import ContextRetriever

logging.basicConfig(level=logging.INFO)

query = """
My name is Lilian Weng.

Can you write a draft for my blog explaining explainability in neural networks?
I'm particularly interested in llm explainability.
"""

retriever = ContextRetriever(mock=False)
documents = retriever.search(query, k=4)

logging.info("Retrieved documents")
for rank, document in enumerate(documents):
    logging.info(f"{rank + 1}: {document}")
