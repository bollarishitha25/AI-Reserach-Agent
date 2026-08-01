import os
from datetime import datetime


def save_report(topic, summary):
    """
    Save the research summary to a text file.
    """

    try:
        # Create reports folder if it doesn't exist
        os.makedirs("reports", exist_ok=True)

        # Current date and time
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

        # Safe filename
        safe_topic = "".join(
            c for c in topic if c.isalnum() or c in (" ", "_", "-")
        ).strip().replace(" ", "_")

        filename = f"reports/{safe_topic}_{timestamp}.txt"

        with open(filename, "w", encoding="utf-8") as file:
            file.write("=" * 60 + "\n")
            file.write("           AI RESEARCH REPORT\n")
            file.write("=" * 60 + "\n\n")
            file.write(f"Topic : {topic}\n")
            file.write(f"Date  : {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}\n")
            file.write("\n")
            file.write("-" * 60 + "\n")
            file.write("SUMMARY\n")
            file.write("-" * 60 + "\n\n")
            file.write(summary)

        print(f"\nReport saved successfully!")
        print(f"Location: {filename}")

    except Exception as e:
        print(f"Error saving report: {e}")