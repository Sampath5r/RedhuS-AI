"""
ChromaDB Setup
RedhuS AI v2.0

Initializes vector database collections.
"""

import chromadb

from config import CHROMA_DB_PATH


# -------------------------------------------------
# Chroma Client
# -------------------------------------------------

client = chromadb.PersistentClient(
    path=CHROMA_DB_PATH
)



# -------------------------------------------------
# Knowledge Base Collection
# -------------------------------------------------

def get_kb_collection():

    collection = client.get_or_create_collection(
        name="knowledge_base"
    )

    return collection



# -------------------------------------------------
# Historical Tickets Collection
# -------------------------------------------------

def get_history_collection():

    collection = client.get_or_create_collection(
        name="ticket_history"
    )

    return collection



# -------------------------------------------------
# Initialize Database
# -------------------------------------------------

def initialize_chroma():

    get_kb_collection()

    get_history_collection()


    print(
        "✅ ChromaDB initialized"
    )



if __name__ == "__main__":

    initialize_chroma()