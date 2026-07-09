from collections import defaultdict, deque
from decimal import Decimal

from lots import Lot


class FIFOEngine:

    def __init__(self):

        self.lots = defaultdict(deque)

        self.realised = []

    def process(self, transactions):

        trades = [

            t for t in transactions

            if t.transaction_type in [

                "INVESTMENT_BUY",
                "INVESTMENT_SELL"

            ]

        ]

        trades.sort(
            key=lambda x: x.timestamp
        )

        for trade in trades:

            if not trade.isin:
                continue

            if trade.transaction_type == "INVESTMENT_BUY":

                self.add_buy(trade)

            elif trade.transaction_type == "INVESTMENT_SELL":

                self.process_sell(trade)

        return self.realised

    def add_buy(self, trade):

        if not trade.shares:
            return

        if not trade.gross_total:
            return

        lot = Lot(

            isin=trade.isin,

            date=trade.timestamp,

            shares=trade.shares,

            total_cost=trade.gross_total,

            currency=trade.gross_currency

        )

        self.lots[
            trade.isin
        ].append(
            lot
        )

    def process_sell(self, trade):

        shares_to_sell = trade.shares

        total_cost = Decimal("0")

        lots_used = []

        while shares_to_sell > 0:

            if not self.lots[trade.isin]:

                raise ValueError(
                    f"No available lots for {trade.isin}"
                )

            lot = self.lots[
                trade.isin
            ][0]

            amount = min(
                shares_to_sell,
                lot.remaining
            )

            cost = lot.consume(
                amount
            )

            total_cost += cost

            lots_used.append(

                {

                    "date": lot.date,

                    "shares": amount,

                    "cost": cost,

                    "isin": lot.isin,

                    "name": lot.name,

                    "ticker": lot.ticker

                }

            )

            shares_to_sell -= amount

            if lot.remaining == 0:

                self.lots[
                    trade.isin
                ].popleft()

        proceeds = (
            trade.gross_total
            or Decimal("0")
        )

        gain = (
            proceeds
            -
            total_cost
        )

        self.realised.append(

            {

                "isin": trade.isin,

                "name": getattr(
                    trade,
                    "name",
                    ""
                ),

                "ticker": getattr(
                    trade,
                    "ticker",
                    ""
                ),

                "date": trade.timestamp,

                "shares": trade.shares,

                "proceeds": proceeds,

                "cost": total_cost,

                "gain": gain,

                "lots": lots_used

            }

        )
