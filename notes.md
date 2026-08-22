Things I want to focus on:
1) Effects of Chunking Strategy (especially for code)
2) Effects of Embedding Model + other retrieval strategies like reranking + metadata filtering
3) Whether prompt engineering / finetuning the llm
for a specific output format makes it feel nicer to use
4) Retrieval Metrics: Retrieval Relevance, MRR
5) Generation Metrics: Faithfulness, Relevance
6) Monitoring and Observability: Token Usage and Cost/ TTFT / Latency / Traces
7) Possibility of adding something agentic

Main features I want:
1) ChatBot Interface. I can talk back and forth with the LLM
2) Structured Output when the LLM is suggesting a strategy: Strategy name, type, source
3) Can produce code after user approves of the strategy

## Rough outline:
User engages in back and forth conversation with LLM until the user approves of a strategy. After user approves strategy, LLM produces code.

## Observations
1) Semantic Similarity sucks when i want to query for code chunks