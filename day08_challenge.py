from time import perf_counter

from studybuddy.chains import stuff_summarize, map_reduce_summarize
from studybuddy.loaders import load_pdf, load_webpage, load_txt


pdf_path = "data/Basic_Python_Introduction.pdf"
txt_path = "data/Python_functions.txt"
web_url = "https://en.wikipedia.org/wiki/Python_(programming_language)"

pdf_docs = load_pdf(pdf_path)
web_docs = load_webpage(web_url)
txt_docs = load_txt(txt_path)


# Print document and metadata
def inspect_documents(name, documents):

    print(f"\n{'-' * 50}")
    print(f"{name}")
    print(f"Number of documents: {len(documents)}")
    print("-" * 50)

    for index, doc in enumerate(documents, start=1):
        print(f"\nDocument {index}")
        print("Metadata:", doc.metadata)


inspect_documents("PDF", pdf_docs)
inspect_documents("WEB PAGE", web_docs)
inspect_documents("TEXT FILE", txt_docs)  



# ==================================
# 7. Measure execution time
# ====================================


print("\nStarting Stuff summarisation...")

start_time = perf_counter()

web_summary = stuff_summarize(pdf_docs)

stuff_time = perf_counter() - start_time


print("\nStarting Map-Reduce summarisation...")

start_time = perf_counter()

pdf_summary = map_reduce_summarize(pdf_docs)

map_reduce_time = perf_counter() - start_time


print(f"Stuff summarisation: {stuff_time:.2f} seconds")
print(f"Map-Reduce summarisation: {map_reduce_time:.2f} seconds")

# 8. Display both summaries
# --------------------------------------------------

print("\n" + "=" * 50)
print("WEB PAGE SUMMARY - STUFF")
print("=" * 50)

print(web_summary)


print("\n" + "=" * 50)
print("PDF SUMMARY - MAP-REDUCE")
print("=" * 50)

print(pdf_summary)