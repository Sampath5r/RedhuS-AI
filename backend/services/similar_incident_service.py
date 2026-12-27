"""
Similar Ticket Search Service
RedhuS AI v2.0

Finds previously resolved similar incidents
using SentenceTransformer embeddings.
"""


from sklearn.metrics.pairwise import cosine_similarity


from database import fetch_all


from services.embedding_service import (
    get_embedding_model
)



# -------------------------------------------------
# Shared Embedding Model
# -------------------------------------------------

model = get_embedding_model()



# -------------------------------------------------
# Find Similar Tickets
# -------------------------------------------------

def find_similar_tickets(
        issue_text,
        limit=5
):


    tickets = fetch_all(
        """
        SELECT
            ticket_id,
            title,
            description,
            resolution
        FROM tickets
        WHERE status='RESOLVED'
        """
    )



    if not tickets:

        return []



    # Query embedding

    query_embedding = model.encode(
        issue_text
    )



    results = []



    for ticket in tickets:



        combined_text = (

            ticket["title"]

            +

            " "

            +

            ticket["description"]

        )



        ticket_embedding = model.encode(
            combined_text
        )



        similarity = cosine_similarity(

            [
                query_embedding
            ],

            [
                ticket_embedding
            ]

        )[0][0]



        results.append({

            "ticket_id":
                ticket["ticket_id"],


            "similarity":
                round(
                    float(similarity),
                    3
                ),


            "resolution":
                ticket["resolution"]

        })



    results.sort(

        key=lambda x:
            x["similarity"],

        reverse=True

    )



    return results[:limit]