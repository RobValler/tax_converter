from collections import defaultdict
from decimal import Decimal


class PortfolioSummary:

    def __init__(self):

        self.securities = defaultdict(
            lambda: {
                "name": None,
                "ticker": None,
                "bought": Decimal("0"),
                "sold": Decimal("0"),
            }
        )


    def process(self, transactions):

        for transaction in transactions:

            if transaction.transaction_type not in [
                "INVESTMENT_BUY",
                "INVESTMENT_SELL"
            ]:
                continue


            if not transaction.isin:
                continue


            security = self.securities[
                transaction.isin
            ]


            security["name"] = (
                transaction.name
                or security["name"]
            )

            security["ticker"] = (
                transaction.ticker
                or security["ticker"]
            )


            if transaction.transaction_type == "INVESTMENT_BUY":

                security["bought"] += (
                    transaction.shares
                    or Decimal("0")
                )


            elif transaction.transaction_type == "INVESTMENT_SELL":

                security["sold"] += (
                    transaction.shares
                    or Decimal("0")
                )


        return self.securities



    def generate_report(self):

        report = []

        for isin, data in self.securities.items():

            remaining = (
                data["bought"]
                -
                data["sold"]
            )


            report.append(
                {
                    "isin": isin,
                    "name": data["name"],
                    "ticker": data["ticker"],
                    "bought": data["bought"],
                    "sold": data["sold"],
                    "remaining": remaining,
                    "status":
                        "OPEN"
                        if remaining > 0
                        else "CLOSED"
                }
            )


        return report
