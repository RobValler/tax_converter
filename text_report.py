from decimal import Decimal
from pathlib import Path


def money(value):

    if value is None:
        return "0.00 €"

    return f"{value.quantize(Decimal('0.01'))} €"


def shares(value):

    if value is None:
        return "0.000000"

    return f"{value.quantize(Decimal('0.000001'))}"


def generate_fifo_report(
    results,
    output_file=None
):

    total_gain = Decimal("0")
    total_loss = Decimal("0")

    lines = []

    def write(*args):

        text = " ".join(str(arg) for arg in args)

        print(text)

        lines.append(text)

    write()
    write("Trading212 Realised Gains Report 2025")
    write("=====================================")

    for result in results:

        gain = result["gain"]

        if gain >= 0:
            total_gain += gain
        else:
            total_loss += gain

        write()
        write("Security:", result["isin"])
        write("Sale date:", result["date"])
        write("Shares sold:", shares(result["shares"]))
        write("Sale proceeds:", money(result["proceeds"]))
        write("Acquisition cost:", money(result["cost"]))

        if gain >= 0:
            write("Realised gain:", money(gain))
        else:
            write("Realised loss:", money(gain))

        write("----------------------------")

    write()
    write("Summary")
    write("=======")
    write()

    write("Realised gains:", money(total_gain))
    write("Realised losses:", money(total_loss))
    write(
        "Net realised result:",
        money(total_gain + total_loss)
    )

    if output_file:

        output_path = Path(output_file)
        output_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with output_path.open(
            "w",
            encoding="utf-8"
        ) as f:

            f.write("\n".join(lines))

        print()
        print(f"Report written to {output_path}")