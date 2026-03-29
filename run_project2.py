import sys
from src.rag_pipeline import ResearchPaperRAG


def main():
    if len(sys.argv) < 3:
        print('Usage: python run_project2.py "paper.pdf" "What is the methodology?"')
        return

    pdf_path = sys.argv[1]
    question = sys.argv[2]

    rag = ResearchPaperRAG()
    chunk_count = rag.build_index(pdf_path)
    result = rag.answer_question(question)

    print("\n===== PROJECT 2 OUTPUT =====\n")
    print(f"Chunks indexed: {chunk_count}\n")
    print("Answer:\n")
    print(result["answer"])


if __name__ == "__main__":
    main()
