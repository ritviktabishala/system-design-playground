from pathlib import Path

from rag.vector_store import VectorStore


KNOWLEDGE_DIR = Path("knowledge")


def load_documents() -> None:

    vector_store = VectorStore()

    vector_store.delete_collection()

    for file_path in KNOWLEDGE_DIR.rglob("*.md"):

        content = file_path.read_text(
            encoding="utf-8"
        )

        document_id = (
            file_path.relative_to(KNOWLEDGE_DIR)
            .as_posix()
        )

        metadata = {
            "source": document_id
        }

        vector_store.add_document(
            document_id=document_id,
            content=content,
            metadata=metadata
        )

        print(
            f"Indexed: {document_id}"
        )

    print(
        f"\nTotal documents: {vector_store.count()}"
    )


if __name__ == "__main__":
    load_documents()