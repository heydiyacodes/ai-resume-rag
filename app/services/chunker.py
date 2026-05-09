import langchain_text_splitters


def chunk_resume(text):
    """
    Split resume into semantic chunks.
    """

    splitter = langchain_text_splitters.RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100,
        separators=[
            "\n\n",
            "\n",
            ". ",
            " "
        ]
    )

    chunks = splitter.split_text(text)

    return chunks