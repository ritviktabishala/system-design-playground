import json
import re
from sqlalchemy.orm import Session

from app.services.graph_service import build_graph
from app.services.summary_service import generate_summary
from app.services.analysis_service import analyze_graph
from app.schemas import AIAnalysisResponse

from rag.architecture_context import (
    generate_architecture_context
)

from rag.retriever import Retriever

from rag.prompt_builder import (
    build_prompt
)

from rag.llm import LLMClient

def parse_llm_json(response: str) -> dict:
    response = response.strip()

    response = re.sub(r"^```json\s*", "", response)
    response = re.sub(r"^```\s*", "", response)
    response = re.sub(r"\s*```$", "", response)

    try:
        return json.loads(response.strip())
    except json.JSONDecodeError as e:
        raise ValueError(
            f"Failed to parse LLM response as JSON:\n{response}"
        ) from e

class RAGService:
    def __init__(self):
        self.retriever = Retriever()
        self.llm = LLMClient()

    def build_review_prompt(
        self,
        db: Session,
        architecture_id: int
    ) -> str:
        graph = build_graph(db, architecture_id)
        summary = generate_summary(graph)
        analysis = analyze_graph(graph)
        
        context = generate_architecture_context(
            graph,
            summary,
            analysis
        )
        
        documents = self.retriever.retrieve(context)
        prompt = build_prompt(context, documents)
        
        return prompt

    def analyse_architecture(
        self,
        db: Session,
        architecture_id: int
    ) -> dict:

        prompt = self.build_review_prompt(
            db,
            architecture_id
        )

        response = self.llm.generate(
            prompt
        )

        return AIAnalysisResponse(
            **parse_llm_json(response)
        )