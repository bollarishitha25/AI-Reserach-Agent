from search import get_research
from summarize import summarize_text
from report import save_report


def main():
    print("=" * 50)
    print("        AI Research Agent")
    print("=" * 50)

    topic = input("Enter Research Topic: ").strip()

    if not topic:
        print("Error: Please enter a valid research topic.")
        return

    try:
        print("\nSearching...\n")
        research = get_research(topic)

        if not research:
            print("No research information found.")
            return

        print("Summarizing...\n")
        summary = summarize_text(research)

        print("=" * 50)
        print("FINAL SUMMARY")
        print("=" * 50)
        print(summary)

        save_report(topic, summary)

        print("\nResearch report saved successfully!")

    except Exception as e:
        print(f"\nError: {e}")


if __name__ == "__main__":
    main()