"""
Duplicate Ticket Detector
RedhuS AI v2.0
"""

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

from database import fetch_all
from config import EMBEDDING_MODEL, SIMILARITY_THRESHOLD


# -------------------------------------------------
# Embedding Model
# -------------------------------------------------

model = SentenceTransformer(
    EMBEDDING_MODEL
)



# -------------------------------------------------
# Generate Embedding
# -------------------------------------------------

def generate_embedding(text):

    return model.encode(
        text
    )



# -------------------------------------------------
# Find Duplicate
# -------------------------------------------------

def detect_duplicate(ticket_text):


    existing_tickets = fetch_all(
        """
        SELECT 
            ticket_id,
            title,
            description
        FROM tickets
        ORDER BY created_at DESC
        LIMIT 100
        """
    )


    if not existing_tickets:

        return {
            "is_duplicate": False,
            "similar_ticket": None,
            "similarity": 0
        }



    new_embedding = generate_embedding(
        ticket_text
    )


    highest_score = 0
    matched_ticket = None



    for ticket in existing_tickets:


        old_text = (
            ticket["title"]
            +
            " "
            +
            ticket["description"]
        )


        old_embedding = generate_embedding(
            old_text
        )


        score = cosine_similarity(

            [
                new_embedding
            ],

            [
                old_embedding
            ]

        )[0][0]



        if score > highest_score:

            highest_score = score

            matched_ticket = ticket



    return {

        "is_duplicate":
            highest_score >= SIMILARITY_THRESHOLD,

        "similar_ticket":
            matched_ticket,

        "similarity":
            round(
                float(highest_score),
                3
            )
    }