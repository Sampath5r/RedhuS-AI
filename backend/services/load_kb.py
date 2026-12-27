"""
Knowledge Base Loader
RedhuS AI v2.0
"""

import os

from sentence_transformers import SentenceTransformer

from services.chroma_setup import get_kb_collection

from config import (
    KNOWLEDGE_BASE_PATH,
    EMBEDDING_MODEL
)



# -------------------------------------------------
# Embedding Model
# -------------------------------------------------

model = SentenceTransformer(
    EMBEDDING_MODEL
)



# -------------------------------------------------
# Load Documents
# -------------------------------------------------

def load_documents():


    documents = []


    for filename in os.listdir(
        KNOWLEDGE_BASE_PATH
    ):


        if filename.endswith(".txt"):


            path = os.path.join(
                KNOWLEDGE_BASE_PATH,
                filename
            )


            with open(
                path,
                "r",
                encoding="utf-8"
            ) as file:


                content = file.read()


            documents.append(
                {
                    "id": filename,
                    "text": content
                }
            )


    return documents



# -------------------------------------------------
# Insert Into Chroma
# -------------------------------------------------

def create_embeddings():


    collection = get_kb_collection()


    documents = load_documents()


    for doc in documents:


        embedding = model.encode(
            doc["text"]
        ).tolist()



        collection.upsert(

            ids=[
                doc["id"]
            ],

            documents=[
                doc["text"]
            ],

            embeddings=[
                embedding
            ]

        )


        print(
            f"Loaded: {doc['id']}"
        )



    print(
        "✅ Knowledge base indexed"
    )



if __name__ == "__main__":

    create_embeddings()