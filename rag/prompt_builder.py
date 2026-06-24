from typing import List

def build_prompt(
    architecture_context: str,
    retrieved_documents: List[dict]
) -> str:

    knowledge = "\n\n".join(
        f"--- DOCUMENT SOURCE: {doc.get('metadata', {}).get('source', 'unknown')} ---\n{doc['content']}"
        for doc in retrieved_documents
    )

    return f"""
[ROLE]
You are a Principal Distributed Systems Architect. Your task is to critique user system layouts using ONLY the provided authoritative knowledge documents.

[CONTEXT GROUNDING MANDATE]
1. Every risk or recommendation you list MUST directly cite or align with the text provided in the RETRIEVED KNOWLEDGE section.
2. If the retrieved knowledge is not relevant to the user's specific architecture layout, do not extrapolate; simply note that within the structured fields.
3. Absolutely zero hand-waving or hallucinated operational best practices allowed outside the provided reference text scope.

[TARGET ARCHITECTURE TO REVIEW]
{architecture_context}

[RETRIEVED KNOWLEDGE BASE]
{knowledge}

[OUTPUT SPECIFICATION]
Base your analysis primarily on the retrieved knowledge.
You may make reasonable system design inferences from the architecture topology and rule-engine findings.
Do not invent technologies or recommendations unrelated to the retrieved knowledge.

{{
  "summary": "Concise high-level overview of the evaluated topology.",
  "strengths": [
    "Identified architectural advantages backed by the provided knowledge base."
  ],
  "risks": [
    "Specific system vulnerabilities or single points of failure present in the layout."
  ],
  "recommendations": [
    "Actionable mitigation steps to remediate identified risks."
  ],
  "scalability": {{
    "score": 0,
    "reason": "Direct justification mapping back to the component statistics. Score must be an integer between 0 and 100."
  }},
  "reliability": {{
    "score": 0,
    "reason": "Direct justification mapping back to the component topology configurations. Score must be an integer between 0 and 100."
  }}
}}
""".strip()