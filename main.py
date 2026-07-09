from collections import Counter

from logger import setup_logger
from parser import load_transactions
from validator import validate
from holdings import HoldingsTracker
from portfolio import PortfolioSummary
from fifo import FIFOEngine
from text_report import generate_fifo_report
from csv_report import generate_csv_report
from pdf_report import generate_pdf_report

VERSION = "1.0.0"

def main():

    logger = setup_logger()

    logger.info(
        "Starting Trading212 Steuerreport v0.2.0"
    )

    logger.info(
        f"Starting Trading212 Steuerreport v{VERSION}"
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

    print("Results Start --->")
    print(results[0])
    print("Results End--->")

    generate_fifo_report(
        results,
        "output/Trading212_FIFO_Capital_Gains_2025.txt"
    )

    generate_csv_report(
        results,
        "output/Trading212_FIFO_Capital_Gains_2025.csv"
    )

    generate_pdf_report(
        results,
        "output/Trading212_FIFO_Capital_Gains_2025.pdf"
    )

    logger.info(
        "Finished successfully"
    )

    print()
    print("==========================================")
    print("Trading212 Steuerreport completed")
    print("==========================================")
    print()
    print("Generated files:")
    print("  ✓ output/steuerreport_2025.txt")
    print("  ✓ output/steuerreport_2025.csv")
    print("  ✓ output/steuerreport_2025.pdf")
    print()

if __name__ == "__main__":

    main()
