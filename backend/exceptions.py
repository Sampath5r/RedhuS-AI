"""
Custom Application Exceptions
RedhuS AI v2.0
"""


class ApplicationException(Exception):
    """
    Base application exception.
    """

    def __init__(
            self,
            message,
            details=None
    ):

        self.message = message

        self.details = details

        super().__init__(
            self.message
        )



# -----------------------------------------------
# Database Exceptions
# -----------------------------------------------

class DatabaseException(ApplicationException):

    pass



# -----------------------------------------------
# Ticket Exceptions
# -----------------------------------------------

class TicketException(ApplicationException):

    pass



class TicketNotFoundException(TicketException):

    pass



class InvalidTicketException(TicketException):

    pass



# -----------------------------------------------
# AI Exceptions
# -----------------------------------------------

class AIServiceException(ApplicationException):

    pass



class RAGException(AIServiceException):

    pass



class LLMException(AIServiceException):

    pass



# -----------------------------------------------
# Validation Exceptions
# -----------------------------------------------

class ValidationException(ApplicationException):

    pass