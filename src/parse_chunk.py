from unstructured.partition.pdf import partition_pdf
from google import genai
from PIL import Image
import pytesseract
from dotenv import load_dotenv
import os


# We will use unstructured to extract elements from the PDF, then use Gemini to describe images, and finally chunk semantically.

def make_chunks():
    # ============================================================================
    # Get the Gemini api key and make the client
    # ============================================================================
    load_dotenv()
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

    # ============================================================================
    # Use unstructured to extract elements from the PDF
    # ============================================================================
    elements = partition_pdf(
        filename="Data/db_normalization.pdf",
        strategy="hi_res",
        infer_table_structure=True,
        extract_images_in_pdf=True,
        extract_image_block_types=["Image", "Table"],
        languages=["eng"]
    )

    # ============================================================================
    # OCR the images and send a prompt along with the OCR to Gemini to get a description
    # as for tables, we will just use the raw text extracted by unstructured, unstructured also provides the html of the table and we can convert the text to markdown if needed but for embeddings, the raw text is usually better
    # ============================================================================
    enriched_content = {}

    for i, element in enumerate(elements):
        if element.category == "Image":
            if element.metadata.image_path:
                try:
                    img = Image.open(element.metadata.image_path)
                    ocr_text = pytesseract.image_to_string(img).strip()
                    prompt = f"""Concise 2-3 sentence description of this image:
                - Content type (table/diagram/chart)
                - Key structure/data
                - Relevance to database normalization
                OCR: {ocr_text}"""
                    resp = client.models.generate_content(model='gemma-3-27b-it', contents=[prompt, img])
                    enriched_content[i] = f"\n[Image: {resp.text.strip()}]\n"
                except:
                    enriched_content[i] = ""

        elif element.category == "Table":
            enriched_content[i] = f"\n[Table: {element.text.strip()}]\n"

    # ============================================================================
    # we will make a list of chunks, each chunk will be a dict with keys: text, section, pages
    # ============================================================================
    def smart_chunking(elements, enriched_content, max_chars=1000, overlap=100):
        chunks = []
        current_chunk = {"text": "", "section": "Intro", "pages": set()}

        def save_chunk(is_overlap=True):
            # this function is ganna save the current chunk and return the dict for the next chunk with the overlap context
            if current_chunk["text"].strip():
                words = current_chunk["text"].split()
                next_ctx = ' '.join(words[-25:]) if is_overlap else ""

                chunks.append({
                    "id": f"chunk_{len(chunks)}",
                    "text": current_chunk["text"].strip(),
                    "section": current_chunk["section"],
                    "pages": list(current_chunk["pages"])
                })

                return {
                    "text": f"[Context: ...{next_ctx}]\n\n" if next_ctx else "", 
                    "section": current_chunk["section"],
                    "pages": set()
                }
            return current_chunk

    # ============================================================================
    # This is the main for loop, we iterate over each element, and decide whether to add it to the current chunk or start a new chunk
    # ============================================================================
        for i, element in enumerate(elements):
            # if we have enriched content for this element, we use that instead of the raw text. if not we use the raw text which is element.text
            content = enriched_content.get(i, element.text) # we will end up with a string either way

            # if the element is a title, that means a new section is starting, so we will make a new chunk, but only if the current chunk is sufficiently large
            if element.category == "Title":
                # if current chunk is big enough, we are ganna save it
                if len(current_chunk["text"]) > 200:
                    current_chunk = save_chunk() # save the current chunk and start a new one
                current_chunk["section"] = content.strip() # if not big enough, we just update the section name with this new section name, probably a sub heading

            # if adding the content exceeds max chars, we save the current chunk as well
            if len(current_chunk["text"]) + len(content) > max_chars:
                current_chunk = save_chunk()

            # now we add the content to the current chunk after our checks
            current_chunk["text"] += content + "\n"
            current_chunk["pages"].add(element.metadata.page_number)

        # Save the final remnant
        save_chunk(is_overlap=False)

        return chunks
    chunks = smart_chunking(elements, enriched_content)
    return chunks


# final_chunks = smart_chunking(elements, enriched_content)
