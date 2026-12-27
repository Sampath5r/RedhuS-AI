"""
RAG Service
RedhuS AI v2.0

Phase 3.8

Responsibilities:
- Retrieve structured Vector RAG documents
- Clean raw ChromaDB results
- Convert RAG results into frontend-safe objects
- Provide RAG context for AI reasoning
- NO dependency on llm_service
"""

from services.vector_rag_service import (
    retrieve_documents
)

from utils import logger


# ============================================================
# Clean RAG Document
# ============================================================

def clean_rag_document(
    document,
    index=0,
    metadata=None,
    distance=None
):
    """
    Convert raw Vector RAG document into
    a clean frontend-safe structure.
    """

    if not document:
        return None

    # --------------------------------------------------------
    # Already structured dictionary
    # --------------------------------------------------------

    if isinstance(document, dict):

        title = document.get(
            "title",
            f"Knowledge Document {index + 1}"
        )

        source = document.get(
            "source",
            "Vector RAG"
        )

        content = document.get(
            "content",
            ""
        )

        similarity = document.get(
            "similarity"
        )

        return {
            "title": str(title),
            "source": str(source),
            "content": str(content),
            "similarity": similarity
        }

    # --------------------------------------------------------
    # Raw string document
    # --------------------------------------------------------

    return {
        "title": f"Knowledge Document {index + 1}",
        "source": "Vector RAG",
        "content": str(document),
        "similarity": distance
    }


# ============================================================
# Get RAG Documents
# ============================================================

def get_rag_documents(query):
    """
    Retrieve and normalize Vector RAG documents.

    Returns:
        List[dict]
    """

    try:

        documents = retrieve_documents(
            query
        )

        if not documents:
            return []

        cleaned_documents = []

        for index, document in enumerate(
            documents
        ):

            cleaned = clean_rag_document(
                document=document,
                index=index
            )

            if cleaned:
                cleaned_documents.append(
                    cleaned
                )

        return cleaned_documents

    except Exception as error:

        logger.exception(
            error
        )

        return []


# ============================================================
# Build RAG Context
# ============================================================

def build_rag_context(query):
    """
    Return clean RAG context for backend/AI usage.

    This function ONLY handles RAG.
    It does NOT call the LLM.
    """

    documents = get_rag_documents(
        query
    )

    if not documents:

        return ""

    context_parts = []

    for document in documents:

        title = document.get(
            "title",
            "Knowledge Document"
        )

        content = document.get(
            "content",
            ""
        )

        if not content:
            continue

        context_parts.append(
            f"{title}\n\n{content}"
        )

    return "\n\n---\n\n".join(
        context_parts
    )


# ============================================================
# RAG Summary
# ============================================================

def get_rag_summary(query):
    """
    Return a small structured summary
    useful for AI reasoning / API responses.
    """

    documents = get_rag_documents(
        query
    )

    return {
        "count": len(documents),
        "documents": documents
    }