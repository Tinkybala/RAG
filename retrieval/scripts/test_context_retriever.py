from retrieval.context_retriever import ContextRetriever

retrieval_pipeline = ContextRetriever()
query = "I'm interested in Pairs Trading. What is that?"
results = retrieval_pipeline.search(query=query)
for i in results:
    print(i)