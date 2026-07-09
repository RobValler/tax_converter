import csv

from datetime import datetime
from decimal import Decimal, InvalidOperation

from models import Transaction


def to_decimal(value):

    if not value:
        return None

    try:
        return Decimal(value)

    except InvalidOperation:
        return None


def classify_action(action):

    # Investment activity

    if action.startswith("Market buy"):
        return "INVESTMENT_BUY"

    if action.startswith("Market sell"):
        return "INVESTMENT_SELL"

    if action.startswith("Dividend"):
        return "INVESTMENT_DIVIDEND"

    if action.startswith("Interest"):
        return "INVESTMENT_INTEREST"


    # Account activity

    if action == "Deposit":
        return "ACCOUNT_DEPOSIT"

    if action == "Withdrawal":
        return "ACCOUNT_WITHDRAWAL"


    # Card activity

    if action == "Card debit":
        return "CARD_PAYMENT"

    if action == "New card cost":
        return "CARD_FEE"

    if action == "Spending cashback":
        return "CARD_CASHBACK"


    return "UNKNOWN"



def load_transactions(filename):

    transactions = []

    with open(
        filename,
        encoding="utf-8-sig",
        newline=""
    ) as file:

        reader = csv.DictReader(file)

        for row_number, row in enumerate(reader, start=2):

            transactions.append(

                Transaction(

                    action=row["Action"],

                    transaction_type=
                        classify_action(
                            row["Action"]
                        ),

                    timestamp=datetime.strptime(
                        row["Time"],
                        "%Y-%m-%d %H:%M:%S"
                    ),

                    isin=row["ISIN"] or None,

                    ticker=row["Ticker"] or None,

                    name=row["Name"] or None,

                    shares=to_decimal(
                        row["No. of shares"]
                    ),

                    price_per_share=to_decimal(
                        row["Price / share"]
                    ),

                    price_currency=
                        row["Currency (Price / share)"]
                        or None,

                    exchange_rate=to_decimal(
                        row["Exchange rate"]
                    ),

                    result=to_decimal(
                        row["Result"]
                    ),

                    result_currency=
                        row["Currency (Result)"]
                        or None,

                    gross_total=to_decimal(
                        row["Gross Total"]
                    ),

                    gross_currency=
                        row["Currency (Gross Total)"]
                        or None,

                    withholding_tax=
                        to_decimal(
                            row["Withholding tax"]
                        ) or Decimal("0"),

                    transaction_id=row["ID"]

                )
            )

    return transactions
