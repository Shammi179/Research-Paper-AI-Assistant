import sys
from src.summarizer import summarize_paper


def main():
    if len(sys.argv) < 2:
        print('Usage: python run_project1.py "paper.pdf"')
        return

    pdf_path = sys.argv[1]
    result = summarize_paper(pdf_path)
    print("\n===== PROJECT 1 OUTPUT =====\n")
    print(result)


if __name__ == "__main__":
    main()
