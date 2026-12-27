"""
AI Team Recommendation Service
RedhuS AI v2.0
"""


TEAM_RULES = {


"Network Support":[

    "wifi",
    "internet",
    "vpn",
    "network",
    "connection"

],


"Hardware Support":[

    "laptop",
    "keyboard",
    "screen",
    "battery",
    "printer"

],


"Software Support":[

    "application",
    "software",
    "install",
    "error"

],


"Security Team":[

    "password",
    "phishing",
    "virus",
    "malware"

],


"Application Support":[

    "portal",
    "website",
    "system error"

]

}



def recommend_team(issue):


    issue = issue.lower()



    scores = {}



    for team,keywords in TEAM_RULES.items():


        score = 0


        for keyword in keywords:


            if keyword in issue:

                score += 1



        scores[team] = score



    best_team = max(
        scores,
        key=scores.get
    )



    if scores[best_team] == 0:

        return "General Support"



    return best_team