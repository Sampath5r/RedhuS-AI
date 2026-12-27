"""
Vector RAG Service
RedhuS AI v2.0 - Phase 3.8

Responsibilities:
- Knowledge Base retrieval
- ChromaDB vector similarity search
- Relevance filtering
- Clean structured RAG documents
- Distance -> relevance conversion
- Safe document parsing
"""

import math
import ast

from services.chroma_setup import (
    get_kb_collection
)

from config import (
    MAX_RAG_RESULTS
)

from services.embedding_service import (
    get_embedding_model
)


# ============================================================
# Configuration
# ============================================================

# Maximum number of documents returned by RAG
DEFAULT_RESULTS = MAX_RAG_RESULTS or 4

# Distance threshold.
#
# IMPORTANT:
# ChromaDB usually returns DISTANCE.
#
# Smaller distance = more similar
#
# We don't want completely unrelated documents
# appearing in the UI.
#
# You can tune this later after testing.
MAX_DISTANCE = 1.45


# ============================================================
# Shared Embedding Model
# ============================================================

model = get_embedding_model()


# ============================================================
# Utility Functions
# ============================================================

def _safe_float(value, default=None):
    """
    Safely convert a value to float.
    """

    try:

        number = float(value)

        if math.isnan(number):
            return default

        if math.isinf(number):
            return default

        return number

    except (
        TypeError,
        ValueError
    ):

        return default


# ------------------------------------------------------------

def _calculate_relevance(distance):
    """
    Convert Chroma distance into a human-readable
    relevance score.

    Smaller distance = higher relevance.

    Formula:

        relevance = 1 / (1 + distance)

    Example:

        distance = 0
        relevance = 1.00

        distance = 1
        relevance = 0.50

    This is NOT a machine-learning probability.
    It is only a normalized relevance indicator.
    """

    distance = _safe_float(
        distance
    )

    if distance is None:
        return 0.0

    relevance = 1 / (
        1 + max(distance, 0)
    )

    return round(
        relevance,
        3
    )


# ------------------------------------------------------------

def _clean_content(content):
    """
    Clean ChromaDB document content.

    Some older documents may contain a Python
    dictionary represented as a string:

        "{'document_id': 1, 'content': '...'}"

    We extract the actual content instead of
    exposing the raw Python dictionary to React.
    """

    if content is None:

        return ""

    # Already a dictionary
    if isinstance(
        content,
        dict
    ):

        return str(
            content.get(
                "content",
                ""
            )
        ).strip()

    content = str(
        content
    ).strip()

    if not content:

        return ""

    # --------------------------------------------------------
    # Try parsing Python-dict-like strings
    # --------------------------------------------------------

    if (
        content.startswith("{")
        and content.endswith("}")
    ):

        try:

            parsed = ast.literal_eval(
                content
            )

            if isinstance(
                parsed,
                dict
            ):

                return str(
                    parsed.get(
                        "content",
                        content
                    )
                ).strip()

        except (
            ValueError,
            SyntaxError
        ):

            pass

    return content


# ------------------------------------------------------------

def _clean_title(
        title,
        document_id
):
    """
    Generate a clean document title.
    """

    if title:

        return str(
            title
        ).strip()

    return (
        f"Knowledge Document "
        f"{document_id}"
    )


# ============================================================
# Core Retrieval
# ============================================================

def retrieve_documents(
        query,
        max_results=None,
        max_distance=MAX_DISTANCE
):
    """
    Retrieve relevant knowledge documents.

    Returns:

    [
        {
            "document_id": 1,
            "title": "VPN Troubleshooting Guide",
            "source": "Vector RAG",
            "content": "...",
            "distance": 0.42,
            "relevance": 0.704
        }
    ]

    Only documents inside the configured distance
    threshold are returned.
    """

    if not query:

        return []

    query = str(
        query
    ).strip()

    if not query:

        return []

    try:

        collection = get_kb_collection()

        # ----------------------------------------------------
        # Create query embedding
        # ----------------------------------------------------

        embedding = model.encode(
            query
        ).tolist()

        # ----------------------------------------------------
        # Number of results
        # ----------------------------------------------------

        n_results = (
            max_results
            if max_results is not None
            else DEFAULT_RESULTS
        )

        # ----------------------------------------------------
        # ChromaDB search
        # ----------------------------------------------------

        results = collection.query(

            query_embeddings=[
                embedding
            ],

            n_results=n_results,

            include=[
                "documents",
                "metadatas",
                "distances"
            ]

        )

        documents = results.get(
            "documents",
            []
        )

        metadatas = results.get(
            "metadatas",
            []
        )

        distances = results.get(
            "distances",
            []
        )

        # ----------------------------------------------------
        # Chroma returns nested lists
        # ----------------------------------------------------

        documents = (
            documents[0]
            if documents
            else []
        )

        metadatas = (
            metadatas[0]
            if metadatas
            else []
        )

        distances = (
            distances[0]
            if distances
            else []
        )

        # ----------------------------------------------------
        # Build clean documents
        # ----------------------------------------------------

        clean_documents = []

        for index, document in enumerate(
            documents
        ):

            # ----------------------------------------------
            # Metadata
            # ----------------------------------------------

            metadata = {}

            if (
                index < len(metadatas)
                and isinstance(
                    metadatas[index],
                    dict
                )
            ):

                metadata = metadatas[index]

            # ----------------------------------------------
            # Distance
            # ----------------------------------------------

            distance = None

            if index < len(distances):

                distance = _safe_float(
                    distances[index]
                )

            # ----------------------------------------------
            # Invalid distance
            # ----------------------------------------------

            if distance is None:

                continue

            # ----------------------------------------------
            # Relevance filtering
            # ----------------------------------------------

            if (
                max_distance is not None
                and distance > max_distance
            ):

                continue

            # ----------------------------------------------
            # Document ID
            # ----------------------------------------------

            document_id = metadata.get(
                "document_id",
                index + 1
            )

            # ----------------------------------------------
            # Title
            # ----------------------------------------------

            title = metadata.get(
                "title"
            )

            title = _clean_title(
                title,
                document_id
            )

            # ----------------------------------------------
            # Source
            # ----------------------------------------------

            source = metadata.get(
                "source",
                "Vector RAG"
            )

            # ----------------------------------------------
            # Clean content
            # ----------------------------------------------

            clean_content = _clean_content(
                document
            )

            if not clean_content:

                continue

            # ----------------------------------------------
            # Relevance
            # ----------------------------------------------

            relevance = _calculate_relevance(
                distance
            )

            # ----------------------------------------------
            # Structured document
            # ----------------------------------------------

            clean_documents.append({

                "document_id": document_id,

                "title": title,

                "source": source,

                "content": clean_content,

                "distance": round(
                    distance,
                    4
                ),

                "relevance": relevance

            })

        # ----------------------------------------------------
        # Sort by distance
        # ----------------------------------------------------

        clean_documents.sort(

            key=lambda item:
            item["distance"]

        )

        return clean_documents

    except Exception as error:

        print(
            "RAG retrieval error:",
            error
        )

        return []


# ============================================================
# Retrieve Context
# ============================================================

def retrieve_context(
        query
):
    """
    Retrieve RAG documents and return
    clean text context for the LLM.
    """

    documents = retrieve_documents(
        query
    )

    if not documents:

        return ""

    context_parts = []

    for document in documents:

        context_parts.append(

            f"""
Knowledge Source:
{document["title"]}

{document["content"]}
""".strip()

        )

    return "\n\n".join(
        context_parts
    )


# ============================================================
# Search Knowledge Documents
# ============================================================

def search_documents(
        query
):
    """
    Raw ChromaDB search.

    This function is retained for compatibility
    with existing code.
    """

    if not query:

        return {}

    try:

        collection = get_kb_collection()

        embedding = model.encode(
            query
        ).tolist()

        return collection.query(

            query_embeddings=[
                embedding
            ],

            n_results=5,

            include=[
                "documents",
                "metadatas",
                "distances"
            ]

        )

    except Exception as error:

        print(
            "RAG document search error:",
            error
        )

        return {}


# ============================================================
# Backward Compatibility
# ============================================================

def get_rag_documents(
        query
):
    """
    Compatibility wrapper.

    Returns the same clean structured
    document format as retrieve_documents().
    """

    return retrieve_documents(
        query
    )