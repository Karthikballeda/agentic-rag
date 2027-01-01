
import re
import unicodedata


def clean_text(text):

    # Normalize Unicode characters
    text = unicodedata.normalize("NFC", text)

    # Normalize line endings
    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    # Remove null and invisible characters
    text = text.replace("\x00", "")
    text = text.replace("\u200b", "")
    text = text.replace("\ufeff", "")

    # Replace repeated horizontal whitespace
    text = re.sub(r"[ \t]+", " ", text)

    # Remove spaces around line breaks
    text = re.sub(r" *\n *", "\n", text)

    # Preserve paragraphs while removing
    # excessive blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)

    # Remove leading and trailing whitespace
    text = text.strip()

    return text


def preprocess_documents(documents):

    cleaned_documents = []

    for document in documents:

        cleaned_text = clean_text(
            document["text"]
        )

        if not cleaned_text:
            continue

        cleaned_documents.append({
            "text": cleaned_text,
            "metadata": document["metadata"].copy()
        })

    return cleaned_documents
