"""
Input Validation Utilities
RedhuS AI v2.0
"""


from constants import (
    VALID_PRIORITIES,
    VALID_TICKET_STATUSES
)



from exceptions import ValidationException



# ------------------------------------------------
# String Validation
# ------------------------------------------------

def validate_required(
        value,
        field_name
):


    if value is None:

        raise ValidationException(

            f"{field_name} is required"

        )


    if isinstance(value,str):

        if not value.strip():

            raise ValidationException(

                f"{field_name} cannot be empty"

            )


    return True



# ------------------------------------------------
# Ticket Validation
# ------------------------------------------------

def validate_ticket_data(ticket):


    required_fields = [

        "title",

        "description"

    ]



    for field in required_fields:

        validate_required(

            ticket.get(field),

            field

        )



    return True



# ------------------------------------------------
# Priority Validation
# ------------------------------------------------

def validate_priority(priority):


    if priority not in VALID_PRIORITIES:


        raise ValidationException(

            f"Invalid priority: {priority}"

        )


    return True



# ------------------------------------------------
# Status Validation
# ------------------------------------------------

def validate_status(status):


    if status not in VALID_TICKET_STATUSES:


        raise ValidationException(

            f"Invalid status: {status}"

        )


    return True



# ------------------------------------------------
# Email Validation
# ------------------------------------------------

def validate_email(email):


    if not email:

        return False



    return (

        "@" in email

        and

        "." in email

    )