
from pathlib import Path
from langchain_core.documents import Document


# Locate the knowledge_base folder
BASE_DIR = Path(__file__).resolve().parents[2]
KNOWLEDGE_BASE_DIR = BASE_DIR / "knowledge_base"


def load_policy_documents() -> list[Document]:

    # Check whether the knowledge base exists
    if not KNOWLEDGE_BASE_DIR.exists():
        raise FileNotFoundError(
            f"Knowledge base not found: {KNOWLEDGE_BASE_DIR}"
        )

    # Find all text files
    files = sorted(KNOWLEDGE_BASE_DIR.glob("*.txt"))

    if not files:
        raise FileNotFoundError(
            "No .txt files found in the knowledge base"
        )

    documents = []

    # Read each file
    for file_path in files:

        content = file_path.read_text(
            encoding="utf-8"
        ).strip()

        if not content:
            continue

        # Convert the text into a LangChain Document
        document = Document(
            page_content=content,
            metadata={
                "source": file_path.name
            }
        )

        documents.append(document)

    if not documents:
        raise ValueError("All knowledge-base files are empty")

    return documents
