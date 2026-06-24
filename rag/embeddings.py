from sentence_transformers import SentenceTransformer

from sentence_transformers import SentenceTransformer

_model = None


def get_model():
    global _model

    if _model is None:
        _model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

    return _model

def generate_embedding(text: str) -> list[float]:
    model = get_model()
    
    return model.encode(
        text,
        normalize_embeddings=True
    ).tolist()