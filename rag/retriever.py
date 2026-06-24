from rag.vector_store import VectorStore


class Retriever:

    def __init__(self):
        self.vector_store = VectorStore()

    def retrieve(
        self,
        context: str,
        k: int = 5
    ) -> list[dict]:

        results = self.vector_store.search(
            query=context,
            n_results=k
        )

        documents = results["documents"][0]
        metadatas = results["metadatas"][0]
        distances = results["distances"][0]

        return [
            {
                "content": document,
                "metadata": metadata,
                "distance": distance
            }
            for document, metadata, distance in zip(
                documents,
                metadatas,
                distances
            )
        ]