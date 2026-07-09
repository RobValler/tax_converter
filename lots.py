from decimal import Decimal


class Lot:

    def __init__(
        self,
        isin,
        date,
        shares,
        total_cost,
        currency,
        name="",
        ticker=""
    ):

        self.isin = isin
        self.date = date

        self.name = name
        self.ticker = ticker

        self.original_shares = shares
        self.remaining = shares

        self.total_cost = total_cost
        self.remaining_cost = total_cost

        self.currency = currency

    def consume(self, shares):

        if shares > self.remaining:

            raise ValueError(
                "Attempt to consume more shares than remain."
            )

        if self.remaining == 0:

            raise ValueError(
                "Lot already fully consumed."
            )

        cost = (
            self.remaining_cost
            * shares
            / self.remaining
        )

        self.remaining -= shares

        self.remaining_cost -= cost

        return cost

    @property
    def cost_per_share(self):

        if self.original_shares == 0:

            return Decimal("0")

        return (
            self.total_cost
            / self.original_shares
        )

    def __repr__(self):

        return (
            f"Lot("
            f"{self.isin}, "
            f"{self.name}, "
            f"{self.remaining}/{self.original_shares})"
        )