import csv
from decimal import Decimal
from pathlib import Path

from formatting import money, shares


def generate_csv_report(
    results,
    output_file
):

    output_path = Path(output_file)

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with output_path.open(
        "w",
        newline="",
        encoding="utf-8"
    ) as csvfile:

        writer = csv.writer(csvfile)

        writer.writerow(

            [

                "Sale Date",
                "Purchase Date",

                "ISIN",
                "Security",
                "Ticker",

                "Shares",

                "Cost Basis (EUR)",
                "Sale Proceeds (EUR)",
                "Gain/Loss (EUR)"

            ]

        )

        for sale in results:

            for lot in sale["lots"]:

                proceeds = (

                    sale["proceeds"]

                    *

                    lot["shares"]

                    /

                    sale["shares"]

                )

                gain = (
                    proceeds
                    -
                    lot["cost"]
                )

                writer.writerow(

                    [

                        sale["date"].strftime(
                            "%Y-%m-%d"
                        ),

                        lot["date"].strftime(
                            "%Y-%m-%d"
                        ),

                        sale["isin"],

                        lot["name"],

                        lot["ticker"],

                        shares(
                            lot["shares"]
                        ),

                        money(
                            lot["cost"]
                        ),

                        money(
                            proceeds
                        ),

                        money(
                            gain
                        )

                    ]

                )

    print()
    print(
        "CSV report complete."
    )
    print(
        f"Rows written: {sum(len(sale['lots']) for sale in results)}"
    )
    print(
        f"File: {output_path}"
    )