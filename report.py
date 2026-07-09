from decimal import Decimal


def money(value):

    if value is None:
        return "0.00 €"

    return (
        f"{value.quantize(Decimal('0.01'))}"
        " €"
    )



def shares(value):

    if value is None:
        return "0.000000"

    return (
        f"{value.quantize(Decimal('0.000001'))}"
    )



def generate_fifo_report(results):

    total_gain = Decimal("0")
    total_loss = Decimal("0")


    print()

    print(
        "Trading212 Realised Gains Report 2025"
    )

    print(
        "====================================="
    )


    for result in results:

        gain = result["gain"]


        if gain >= 0:

            total_gain += gain

        else:

            total_loss += gain



        print()

        print(
            "Security:",
            result["isin"]
        )

        print(
            "Sale date:",
            result["date"]
        )

        print(
            "Shares sold:",
            shares(result["shares"])
        )

        print(
            "Sale proceeds:",
            money(result["proceeds"])
        )

        print(
            "Acquisition cost:",
            money(result["cost"])
        )


        if gain >= 0:

            print(
                "Realised gain:",
                money(gain)
            )

        else:

            print(
                "Realised loss:",
                money(gain)
            )


        print(
            "----------------------------"
        )


    print()

    print(
        "Summary"
    )

    print(
        "======="
    )

    print()

    print(
        "Realised gains:",
        money(total_gain)
    )

    print(
        "Realised losses:",
        money(total_loss)
    )

    print(
        "Net realised result:",
        money(
            total_gain + total_loss
        )
    )
