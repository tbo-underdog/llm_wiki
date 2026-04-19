import fitz
from ollama import chat
from ollama import ChatResponse
import os

def read_pdfs_from_dir(directory) -> str:
    raw_text =""
    for f in os.listdir(directory):
        if f.endswith(".pdf"):
            doc = fitz.open(os.path.join(directory, f))
            for page in doc:
                raw_text += page.get_text()
    return raw_text

def wiki_test(content):
    response: ChatResponse = chat(model="", messages=[
        {
            'role': 'user',
            'content': f"Read the papers in {content} and create entity pages in wiki/. For each key concept create a markdown file with a summary, explanation, related links using [[brackets]], and note any contradictions between papers",
        }
    ])

    print(response['message']['content'])

if __name__ == '__main__':
    folder_path = "./raw"
    content = read_pdfs_from_dir(folder_path)
    wiki_test(content)
