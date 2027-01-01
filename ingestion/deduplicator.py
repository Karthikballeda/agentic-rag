
import hashlib

from pathlib import Path


def calculate_file_hash(file_path):

    file_path = Path(file_path)

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:

        while True:

            block = file.read(8192)

            if not block:
                break

            sha256.update(block)

    return sha256.hexdigest()


def calculate_text_hash(text):

    return hashlib.sha256(
        text.encode("utf-8")
    ).hexdigest()
