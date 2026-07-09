from decimal import Decimal


class Lot:

    def __init__(
        self,
        isin,
        date,
        shares,
        total_cost,
        currency
    ):

        self.isin = isin
        self.date = date
        self.shares = shares
        self.remaining = shares
        self.total_cost = total_cost
        self.currency = currency


    @property
    def cost_per_share(self):

        if self.shares == 0:
            return Decimal("0")

        return (
            self.total_cost
            /
            self.shares
        )


    def consume(self, amount):

        if amount > self.remaining:

            raise ValueError(
                "Cannot consume more shares than available"
            )


        cost = (
            amount
            *
            self.cost_per_share
        )


        self.remaining -= amount


        return cost
