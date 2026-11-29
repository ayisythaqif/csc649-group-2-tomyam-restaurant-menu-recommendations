
import pandas as pd
import chromadb

from pathlib import Path
from sentence_transformers import SentenceTransformer


# ==========================================
# 1. PROJECT CONFIGURATION
# ==========================================

PROJECT_DIR = Path(__file__).resolve().parents[2]

FAQ_CSV_PATH = (
    PROJECT_DIR /"backend"/ "data" / "restaurant_questions_answers.csv"
)

CHROMA_DB_PATH = PROJECT_DIR / "chroma_db"

COLLECTION_NAME = "restaurant_faq"

EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"

# Number of FAQs to retrieve for each question
TOP_K = 3


# ==========================================
# 2. LOAD LOCAL EMBEDDING MODEL
# ==========================================

print("Loading Sentence Transformers model...")

embedding_model = SentenceTransformer(
    EMBEDDING_MODEL_NAME
)

print("Embedding model loaded successfully!")


# ==========================================
# 3. INITIALIZE CHROMADB
# ==========================================

chroma_client = chromadb.PersistentClient(
    path=str(CHROMA_DB_PATH)
)

print("ChromaDB initialized!")


# ==========================================
# 4. GENERATE EMBEDDINGS
# ==========================================

def generate_embeddings(texts):
    """
    Generate embeddings for multiple FAQ documents.
    Runs locally using Sentence Transformers.
    """

    embeddings = embedding_model.encode(
        texts,
        convert_to_numpy=True,
        show_progress_bar=True,
        normalize_embeddings=True
    )

    return embeddings.tolist()


def generate_query_embedding(question):
    """
    Generate an embedding for the user's question.
    """

    embedding = embedding_model.encode(
        question,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    return embedding.tolist()


# ==========================================
# 5. LOAD FAQ DATASET
# ==========================================

def load_faq_dataset():

    print("\nLoading FAQ dataset...")

    if not FAQ_CSV_PATH.exists():
        raise FileNotFoundError(
            f"FAQ dataset not found: {FAQ_CSV_PATH}"
        )

    df = pd.read_csv(FAQ_CSV_PATH)

    required_columns = ["Question", "Answer"]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(
                f"Missing required CSV column: {column}"
            )

    df = df.dropna(subset=required_columns)

    df["Question"] = df["Question"].astype(str).str.strip()
    df["Answer"] = df["Answer"].astype(str).str.strip()

    df = df[
        (df["Question"] != "") &
        (df["Answer"] != "")
    ]

    df = df.reset_index(drop=True)

    print(f"Total FAQs loaded: {len(df)}")

    return df


# ==========================================
# 6. BUILD FAQ VECTOR INDEX
# ==========================================

def build_faq_index():

    print("\nBuilding FAQ index...")

    # Load FAQ dataset
    df = load_faq_dataset()

    if df.empty:
        print("No FAQ records found.")
        return

    # Combine question and answer into one document
    documents = []

    for _, row in df.iterrows():

        document = (
            f"Question: {row['Question']}\n"
            f"Answer: {row['Answer']}"
        )

        documents.append(document)

    # Generate unique IDs
    ids = [
        f"faq_{i}"
        for i in range(len(documents))
    ]

    # Prepare metadata
    metadatas = []

    for _, row in df.iterrows():

        metadatas.append({
            "question": row["Question"],
            "answer": row["Answer"]
        })

    # Generate embeddings locally
    print("\nGenerating FAQ embeddings...")

    embeddings = generate_embeddings(documents)

    print("\nEmbeddings generated successfully!")

    # Rebuild only the FAQ collection
    existing_collections = [
        collection.name
        for collection in chroma_client.list_collections()
    ]

    if COLLECTION_NAME in existing_collections:

        chroma_client.delete_collection(
            name=COLLECTION_NAME
        )

    collection = chroma_client.create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"}
    )

    # Store documents and embeddings
    print("\nSaving FAQs to ChromaDB...")

    collection.add(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )

    print("\n===================================")
    print("FAQ INDEX BUILT SUCCESSFULLY!")
    print(f"Total FAQs indexed: {collection.count()}")
    print("===================================")


# ==========================================
# 7. GET FAQ COLLECTION
# ==========================================

def get_faq_collection():

    try:
        collection = chroma_client.get_collection(
            name=COLLECTION_NAME
        )

        return collection

    except Exception as error:

        raise RuntimeError(
            "FAQ collection not found. "
            "Run build_faq_index() first."
        ) from error


# ==========================================
# 8. RETRIEVE RELEVANT FAQs
# ==========================================

def retrieve_faqs(question, n_results=TOP_K):
    """
    Retrieve FAQs that are semantically similar
    to the user's question.
    """

    collection = get_faq_collection()

    if collection.count() == 0:
        return []

    # Generate question embedding
    query_embedding = generate_query_embedding(question)

    # Prevent requesting more results than available
    n_results = min(
        n_results,
        collection.count()
    )

    # Search ChromaDB
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results,
        include=[
            "documents",
            "metadatas",
            "distances"
        ]
    )

    retrieved_faqs = []

    for i in range(len(results["ids"][0])):

        metadata = results["metadatas"][0][i]

        retrieved_faqs.append({

            "question": metadata["question"],

            "answer": metadata["answer"],

            "document": results["documents"][0][i],

            "distance": results["distances"][0][i]

        })

    return retrieved_faqs


# ==========================================
# 9. GENERATE FAQ CONTEXT
# ==========================================

def get_faq_context(question, n_results=TOP_K):
    """
    Convert retrieved FAQs into context
    that can be passed to an LLM.
    """

    faqs = retrieve_faqs(
        question,
        n_results
    )

    if not faqs:
        return "No relevant FAQ information found."

    context = ""

    for index, faq in enumerate(faqs, start=1):

        context += (
            f"\nFAQ {index}\n"
            f"Question: {faq['question']}\n"
            f"Answer: {faq['answer']}\n"
        )

    return context


# ==========================================
# 10. TEST FAQ RETRIEVAL
# ==========================================

def test_faq_retrieval():

    print("\n===================================")
    print("RESTAURANT FAQ RETRIEVAL TEST")
    print("===================================")

    while True:

        question = input(
            "\nAsk a restaurant question "
            "(type 'exit' to stop): "
        ).strip()

        if question.lower() == "exit":
            print("Goodbye!")
            break

        if not question:
            print("Please enter a question.")
            continue

        faqs = retrieve_faqs(question)

        print("\nRelevant FAQs:")

        if not faqs:
            print("No relevant FAQs found.")
            continue

        for index, faq in enumerate(faqs, start=1):

            print(f"\nResult {index}")
            print(f"Question: {faq['question']}")
            print(f"Answer: {faq['answer']}")
            print(f"Distance: {faq['distance']:.4f}")


# ==========================================
# 11. MAIN
# ==========================================

if __name__ == "__main__":

    build_faq_index()

    test_faq_retrieval()
