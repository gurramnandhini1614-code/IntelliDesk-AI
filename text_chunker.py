from document_loader import documents

chunk_size = 500

chunk_overlap = 100

step = chunk_size - chunk_overlap

chunks = []

for document in documents:

    for i in range(0, len(document), step):

        chunk = document[i:i + chunk_size]

        chunks.append(chunk)

        if i + chunk_size >= len(document):
            break

print(f"\nTotal chunks created: {len(chunks)}")

print("\nFirst chunk:")

print(chunks[0])