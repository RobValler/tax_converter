from decimal import Decimal


def money(value):

    if value is None:
        return ""

    return f"{value.quantize(Decimal('0.01'))}"


def shares(value):

    if value is None:
        return ""

    return f"{value.quantize(Decimal('0.000001'))}"