import sys
from src.agents import run_research_assistant


def main():
    if len(sys.argv) < 2:
        print('Usage: python run_project3.py "paper.pdf"')
        return

    pdf_path = sys.argv[1]
    result = run_research_assistant(pdf_path)

    print("\n===== PROJECT 3 OUTPUT =====\n")
    print("\n--- Paper Summarizer Agent ---\n")
    print(result["paper_summarizer_agent"])
    print("\n--- Citation Extractor Agent ---\n")
    print(result["citation_extractor_agent"])
    print("\n--- Research Gap Finder Agent ---\n")
    print(result["research_gap_finder_agent"])


if __name__ == "__main__":
    main()
