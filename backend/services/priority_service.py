"""
Priority Prediction Service
RedhuS AI v2.0
"""


CRITICAL_WORDS = [

    "server down",
    "production failure",
    "security breach",
    "data loss",
    "cannot login"

]


HIGH_WORDS = [

    "urgent",
    "not working",
    "failure",
    "broken"

]



def predict_priority(text):


    text = text.lower()



    for word in CRITICAL_WORDS:

        if word in text:

            return "CRITICAL"



    for word in HIGH_WORDS:

        if word in text:

            return "HIGH"



    return "MEDIUM"