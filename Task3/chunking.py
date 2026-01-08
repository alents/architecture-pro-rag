import tiktoken
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from pathlib import Path
import os

_encoding = tiktoken.get_encoding("cl100k_base")

def _count_tokens(text: str) -> int:
    return len(_encoding.encode(text))

def _get_chunk_index(index_dict, doc_name):
    index = index_dict.get(doc_name, 0)
    index_dict[doc_name] = index + 1
    return index

def _add_meta_data(split_docs, source_docs):
    final_docs = []
    index_dict = {}
    for doc in split_docs:
        source_name = doc.metadata['source_name']
        source_text = source_docs[source_name]
        # start_index
        start_index = source_text.find(doc.page_content)
        if start_index == -1:
            # fallback, если не нашли точный фрагмент
            start_index = 0
        end_index = start_index + len(doc.page_content)
        chunk_idx = _get_chunk_index(index_dict, source_name)
        final_docs.append({
            "id": f"{source_name}::chunk_{chunk_idx:03d}",
            "text": doc.page_content,
            "metadata": {
                **doc.metadata,
                "chunk_index": chunk_idx,
                "start_index": start_index,
                "end_index": end_index,
                "token_count": _count_tokens(doc.page_content)
            }
        })
    return final_docs

def _get_doc_name(file_path):
    return Path(file_path).name

def _get_doc_text(doc_path):
    with open(doc_path) as f:
        return f.read()


def chunk_docs(base_path, doc_rel_paths, category):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=700,
        chunk_overlap=160,
        length_function=_count_tokens,
        separators=[
            "\n\n",
            "\n"
        ],
        add_start_index=False
    )

    docs = []
    # исходные тексты для корректного нахождения start_index
    original_doc_texts = {}
    for rel_path in doc_rel_paths:
        full_path = os.path.join(base_path, rel_path)
        doc_name = _get_doc_name(full_path)
        doc_text = _get_doc_text(full_path)
        original_doc_texts[doc_name] = doc_text
        print("Chunk doc", rel_path)
        doc = Document(
            page_content=doc_text,
            metadata={
                "source_category": category,
                "source_path": rel_path,
                "source_name": doc_name
            }
        )
        docs.append(doc)

    split_docs = text_splitter.split_documents(docs)

    return _add_meta_data(split_docs, original_doc_texts)

__all__ = ['chunk_docs']

# chunks = text_splitter.split_text(text)
# for i, chunk in enumerate(chunks):
#     token_count = count_tokens(chunk)
#     print(f"Chunk {i}: {token_count} tokens")
#     print(chunk[:200])
#     print("-" * 40)
