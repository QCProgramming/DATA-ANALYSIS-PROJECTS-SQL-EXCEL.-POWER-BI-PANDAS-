"""
CLEANUP MODULE

Purpose:
Remove generated outputs
from previous project runs.
"""

import os


def cleanup_previous_outputs():

    folders = [

        "charts",

        "reports",

        "exports",

        "logs"

    ]

    for folder in folders:

        if not os.path.exists(folder):

            continue

        for file in os.listdir(folder):

            file_path = os.path.join(

                folder,

                file

            )

            try:

                if os.path.isfile(file_path):

                    os.remove(file_path)

            except Exception:

                pass