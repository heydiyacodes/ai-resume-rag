def retrieve_relevant_chunks(
    vector_store,
    query,
    k=3
):
    """
    Retrieve most relevant resume chunks.
    """

    results = vector_store.similarity_search(
        query,
        k=k
    )

    return results