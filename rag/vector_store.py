from pathlib import Path
import chromadb
from chromadb.api.models.Collection import Collection

DB_PATH = Path("rag/data")
COLLECTION_NAME = "system_design_knowledge"

class VectorStore:
    def __init__(self) -> None:
        self.client = chromadb.PersistentClient(path=str(DB_PATH))
        self.collection: Collection = self.client.get_or_create_collection(
            name=COLLECTION_NAME
        )

    def add_document(
        self,
        document_id: str,
        content: str,
        metadata: dict | None = None
    ) -> None:
        self.collection.add(
            ids=[document_id],
            documents=[content],
            metadatas=[metadata or {}]
        )

    def search(
        self,
        query: str,
        n_results: int = 5
    ) -> dict:
        return self.collection.query(
            query_texts=[query],
            n_results=n_results
        )

    def delete_collection(self) -> None:
        self.client.delete_collection(COLLECTION_NAME)

    def count(self) -> int:
        return self.collection.count()