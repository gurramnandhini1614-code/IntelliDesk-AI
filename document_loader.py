from pathlib import Path

folder_path = Path("knowledge_base")

documents = []

for file_path in sorted(folder_path.glob("*.txt")):

    content = file_path.read_text(encoding="utf-8")

    documents.append(content)

    print(f"Loaded: {file_path.name}")

print(f"\nTotal documents loaded: {len(documents)}")