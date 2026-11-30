import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


def get_next_lesson():
    # Load map and progress
    with open(BASE_DIR / "curriculum.json", 'r') as f:
        curriculum = json.load(f)
    with open(BASE_DIR / "progress.json", 'r') as f:
        progress = json.load(f)

    # Get the current lesson file name
    mod_idx = progress["current_module"]
    les_idx = progress["current_lesson"]

    lesson_filename = curriculum["modules"][mod_idx]["lessons"][les_idx]

    return lesson_filename


def mark_lesson_complete():
    # Logic to increment the counters
    # (We will build the update logic once you've set up these files)
    print("Moving to the next lesson...")


if __name__ == "__main__":
    print(f"Your next lesson is: {get_next_lesson()}")


    def mark_lesson_complete():
        # Load existing progress
        with open(BASE_DIR / "progress.json", 'r') as f:
            progress = json.load(f)

        # Increment lesson
        progress["current_lesson"] += 1

        # Save the updated progress
        with open(BASE_DIR / "progress.json", 'w') as f:
            json.dump(progress, f, indent=4)
        print("✅ Progress saved! Ready for the next lesson.")