import os
from pathlib import Path
from src.engine import load_lesson, index_lesson_in_memory
from src.utils.logger import logger

# Set up paths
BASE_DIR = Path(__file__).resolve().parent.parent
LESSONS_DIR = BASE_DIR / "lessons"


def run_ingestion():
    """
    Scans the lessons directory and indexes all .md files
    into the Vector Database for Long-Term Memory.
    """
    logger.info("Starting Ingestion Sprint: Migrating lessons to Vector DB...")

    # 1. Find all lesson files
    lesson_files = [f for f in os.listdir(LESSONS_DIR) if f.endswith(".md")]

    if not lesson_files:
        logger.warning("No lesson files found in the /lessons directory.")
        return

    for lesson_file in lesson_files:
        try:
            # 2. Load the content
            content = load_lesson(lesson_file)

            # 3. Create metadata (this is the 'Senior Move' for filtering later)
            lesson_id = lesson_file.replace(".md", "")
            metadata = {
                "title": lesson_id.replace("_", " ").title(),
                "category": "General Coding",
                "difficulty": "Beginner"
            }

            # 4. Index into memory
            index_lesson_in_memory(lesson_id, content, metadata)

        except Exception as e:
            logger.error(f"Failed to ingest {lesson_file}: {e}")

    logger.info("Ingestion Sprint Complete. AI Brain is now synced.")


if __name__ == "__main__":
    run_ingestion()