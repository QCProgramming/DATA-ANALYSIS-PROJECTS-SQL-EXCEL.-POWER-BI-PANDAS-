# project_logger.py

from datetime import datetime


def project_log(action):

    with open(
        "project_log.txt",
        "a"
    ) as file:

        file.write(
            f"{datetime.now()} - "
            f"{action}\n"
        )