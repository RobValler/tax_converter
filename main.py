from collections import Counter

from logger import setup_logger
from parser import load_transactions
from validator import validate
from holdings import HoldingsTracker
from portfolio import PortfolioSummary
from fifo import FIFOEngine
from report import generate_fifo_report


def main():

    logger = setup_logger()

    logger.info(
        "Starting Trading212 Steuerreport v0.2.0"
    )


    # --------------------------------
    # Load Trading 212 CSV
    # --------------------------------

    transactions = load_transactions(
        "input/Trading212_2025.csv"
    )


    # --------------------------------
    # Validate transactions
    # --------------------------------

    validate(
        transactions
    )


    # --------------------------------
    # Transaction summary
    # --------------------------------

    summary = Counter(
        t.transaction_type
        for t in transactions
    )


    print()
    print(
        "Trading212 Summary"
    )
    print(
        "=================="
    )
    print()

    print(
        f"Total transactions: {len(transactions)}"
    )

    print()

    for category, count in summary.items():

        print(
            f"{category}: {count}"
        )


    # --------------------------------
    # Holdings validation
    # --------------------------------

    tracker = HoldingsTracker()

    tracker.process(
        transactions
    )

    problems = tracker.validate()


    print()
    print(
        "Holdings Check"
    )
    print(
        "=============="
    )


    if problems:

        print(
            "Problems detected:"
        )

        for problem in problems:

            print(problem)

    else:

        print(
            "✓ No negative holdings detected"
        )



    # --------------------------------
    # Portfolio summary
    # --------------------------------

    portfolio = PortfolioSummary()

    portfolio.process(
        transactions
    )

    report = portfolio.generate_report()


    print()
    print(
        "Portfolio Summary"
    )
    print(
        "================="
    )


    for item in report:

        print()

        print(
            item["name"]
            or "Unknown Security"
        )

        print(
            "ISIN:",
            item["isin"]
        )

        print(
            "Ticker:",
            item["ticker"]
        )

        print(
            "Bought:",
            item["bought"]
        )

        print(
            "Sold:",
            item["sold"]
        )

        print(
            "Remaining:",
            item["remaining"]
        )

        print(
            "Status:",
            item["status"]
        )



    # --------------------------------
    # FIFO calculation
    # --------------------------------

    fifo = FIFOEngine()

    results = fifo.process(
        transactions
    )

    generate_fifo_report(
        results,
        "output/steuerreport_2025.txt"
    )


    print()
    print(
        "FIFO Results"
    )
    print(
        "============"
    )


    for result in results[:10]:

        print()

        print(
            "Security:",
            result["isin"]
        )

        print(
            "Date:",
            result["date"]
        )

        print(
            "Shares:",
            result["shares"]
        )

        print(
            "Proceeds:",
            result["proceeds"]
        )

        print(
            "Cost:",
            result["cost"]
        )

        print(
            "Gain/Loss:",
            result["gain"]
        )


    logger.info(
        "Finished successfully"
    )



if __name__ == "__main__":

    main()
