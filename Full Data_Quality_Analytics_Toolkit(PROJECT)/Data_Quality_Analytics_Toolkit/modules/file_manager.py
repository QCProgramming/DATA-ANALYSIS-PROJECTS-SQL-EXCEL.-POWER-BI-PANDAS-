"""
FILE MANAGER

Purpose:
Move generated outputs into
project-specific folders.
"""

import os

import shutil


def organize_outputs(project_path):

    output_folders = [

        "charts",

        "reports",

        "exports",

        "logs"

    ]

    for folder in output_folders:

        if not os.path.exists(folder):

            continue

        destination = os.path.join(

            project_path,

            folder

        )

        os.makedirs(

            destination,

            exist_ok=True

        )

        for file in os.listdir(folder):

            source_file = os.path.join(

                folder,

                file

            )

            if os.path.isfile(source_file):

                destination_file = os.path.join(

                    destination,

                    file

                )

                shutil.copy2(

                    source_file,

                    destination_file

                )