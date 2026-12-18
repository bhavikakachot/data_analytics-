class InvalidTicketError(Exception):
    pass


def validate_row(row):
    ticket_type = row["ticket_type"]
    if ticket_type not in ("Day", "Pass"):
        raise InvalidTicketError(f"Invalid ticket type: {ticket_type}")

    amount = int(row["amount_inr"])
    expected_amount = 150 if ticket_type == "Day" else 350
    if amount != expected_amount:
        raise InvalidTicketError(
            f"{ticket_type} ticket must cost {expected_amount}, got {amount}"
        )


test_rows = [
    {"reg_id": "FEST001", "ticket_type": "Day", "amount_inr": "150"},
    {"reg_id": "FEST002", "ticket_type": "Pass", "amount_inr": "350"},
    {"reg_id": "FEST003", "ticket_type": "VIP", "amount_inr": "150"},
    {"reg_id": "FEST004", "ticket_type": "Day", "amount_inr": "350"},
    {"reg_id": "FEST005", "ticket_type": "Day", "amount_inr": "abc"},
]

for row in test_rows:
    try:
        validate_row(row)
        print(f"{row['reg_id']}: valid")
    except (InvalidTicketError, ValueError) as error:
        print(f"{row['reg_id']}: {error}")