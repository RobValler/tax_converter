import logging
from collections import Counter


def validate(transactions):

    logger = logging.getLogger()


    logger.info(
        f"{len(transactions)} transactions loaded"
    )


    # Transaction categories

    counts = Counter(
        t.transaction_type
        for t in transactions
    )


    logger.info(
        "Transaction summary:"
    )

    for category, count in counts.items():

        logger.info(
            f"{category}: {count}"
        )


    # Duplicate IDs

    ids = [
        t.transaction_id
        for t in transactions
        if t.transaction_id
    ]


    duplicates = [

        item
        for item, count in Counter(ids).items()
        if count > 1

    ]


    if duplicates:

        logger.warning(
            f"{len(duplicates)} duplicate IDs found"
        )

        for duplicate in duplicates:

            matches = [

                t
                for t in transactions
                if t.transaction_id == duplicate

            ]

            logger.warning(
                f"Duplicate ID {duplicate}:"
            )

            for match in matches:

                logger.warning(
                    f" - {match.action} "
                    f"{match.timestamp}"
                )

    else:

        logger.info(
            "No duplicate IDs found"
        )


    # Unknown actions

    unknown = [

        t
        for t in transactions
        if t.transaction_type == "UNKNOWN"

    ]


    if unknown:

        logger.warning(
            f"{len(unknown)} unknown actions"
        )

        for item in unknown:

            logger.warning(
                item.action
            )

    else:

        logger.info(
            "No unknown actions"
        )
