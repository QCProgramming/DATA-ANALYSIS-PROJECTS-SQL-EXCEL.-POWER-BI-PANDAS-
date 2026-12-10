"""
PROJECT SETUP

Purpose:
Create a project folder
on the Desktop.
"""

import os


def create_project_structure(
    project_name
):

    desktop = os.path.join(

        os.path.expanduser("~"),

        "Desktop"

    )

    project_name = (

        project_name
        .strip()
        .replace(" ", "_")

    )

    project_path = os.path.join(

        desktop,

        project_name

    )

    folders = [

        project_path,

        os.path.join(
            project_path,
            "raw_data"
        ),

        os.path.join(
            project_path,
            "exports"
        ),

        os.path.join(
            project_path,
            "charts"
        ),

        os.path.join(
            project_path,
            "reports"
        ),

        os.path.join(
            project_path,
            "logs"
        ),

        os.path.join(
            project_path,
            "documentation"
        )

    ]

    for folder in folders:

        os.makedirs(
            folder,
            exist_ok=True
        )

    return project_path