
import json
from ingest.pipeline import (
    load_pdfs,
    fixed_size_chunking,
    heading_based_chunking
)

# Load PDF documents
documents = load_pdfs("manuals")

print("Pages extracted:", len(documents))

# Apply both chunking strategies
fixed_chunks = fixed_size_chunking(documents)
heading_chunks = heading_based_chunking(documents)

# Save chunks
with open("fixed_chunks.json", "w", encoding="utf-8") as f:
    json.dump(fixed_chunks, f, indent=4, ensure_ascii=False)

with open("heading_chunks.json", "w", encoding="utf-8") as f:
    json.dump(heading_chunks, f, indent=4, ensure_ascii=False)

print("\nFixed-size chunks:", len(fixed_chunks))
print("Heading-based chunks:", len(heading_chunks))

print("\nChunking completed successfully!")
