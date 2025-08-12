from vector_store import get_vector_store

def main():
    vectorstore = get_vector_store()

    # Enable MMR in the retriever
    retriever = vectorstore.as_retriever(
    search_type="mmr",                   # <-- This enables MMR
    search_kwargs={"k": 3, "lambda_mult": 0.5}  # k = top results, lambda_mult = relevance-diversity balance
    )

    query = "What is langchain?"
    results = retriever.invoke(query)

    for i, doc in enumerate(results):
        print(f"\n--- Result {i+1} ---")
        print(doc.page_content)



if __name__ == "__main__":
    main()

