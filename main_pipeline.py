from rag_pipeline import (
    setup_vectorstore,
    ask_question
)

vectorstore = setup_vectorstore(
    "data/DDPM.pdf"
)

while True:

    query = input("\nAsk a question (or type exit): ")

    if query.lower() == "exit":
        break

    response = ask_question(
        query,
        vectorstore
    )

    print("\nAnswer:\n")

    print(response)