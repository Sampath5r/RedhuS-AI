"""
Analytics Service
RedhuS AI v2.0
"""


from repositories.ticket_repository import (
    TicketRepository
)



class AnalyticsService:



    def __init__(self):

        self.repository = (
            TicketRepository()
        )



    def get_dashboard_metrics(
            self
    ):


        tickets = (

            self.repository
            .get_all_tickets(
                limit=10000
            )

        )



        total = len(
            tickets
        )


        open_count = len([

            t for t in tickets

            if t["status"]=="OPEN"

        ])



        resolved = len([

            t for t in tickets

            if t["status"]=="RESOLVED"

        ])



        critical = len([

            t for t in tickets

            if t["priority"]=="CRITICAL"

        ])



        return {


            "total_tickets":
                total,


            "open_tickets":
                open_count,


            "resolved_tickets":
                resolved,


            "critical_tickets":
                critical


        }