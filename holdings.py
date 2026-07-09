from collections import defaultdict
from decimal import Decimal


class HoldingsTracker:

    def __init__(self):

        self.positions = defaultdict(
            Decimal
        )


    def process(self, transactions):

        # Work only with investment trades

        trades = [

            t for t in transactions

            if t.transaction_type in [

                "INVESTMENT_BUY",
                "INVESTMENT_SELL"

            ]

        ]


        # Must be chronological

        trades.sort(
            key=lambda x: x.timestamp
        )


        for trade in trades:

            if not trade.isin:

                continue


            if not trade.shares:

                continue


            if trade.transaction_type == "INVESTMENT_BUY":

                self.positions[trade.isin] += (
                    trade.shares
                )


            elif trade.transaction_type == "INVESTMENT_SELL":

                self.positions[trade.isin] -= (
                    trade.shares
                )


        return self.positions



    def validate(self):

        problems = []

        for isin, shares in self.positions.items():

            if shares < Decimal("0"):

                problems.append(
                    {
                        "isin": isin,
                        "shares": shares
                    }
                )

        return problems
