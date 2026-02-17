import os
from PIL import Image
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer

# Unified File Loader function for Images
# NOTE: Text will use LangChain loaders
def load_document(file_path):
    try:
        ext = os.path.splitext(file_path)[1].lower()  #getting the file format
        
        #loading the text files
        if ext in ['.md', '.txt', '.py']:
            text_file = open(file_path, 'r', encoding = 'utf-8').read()
            return text_file
        #loading the pdf files
        elif ext in ['.pdf', '.PDF']:
            pdf_file = PdfReader(file_path).pages
            text_pdf = ""
            for page in pdf_file:
                text_pdf += page.extract_text()
            return text_pdf
        #loading the image files
        elif ext in ['.png', '.jpg', '.jpeg']:
            img_file = Image.open(file_path)
            return img_file
        else:
            return None

    #except block for error cases    
    except FileNotFoundError:
        print("File not found")
        return None
    except Exception as e:
        print(f"Error loading {file_path}: {str(e)}")
        return None
    

# Function to chunk a single text
def chunk_text(text, chunk_size = 500, overlap = 100):
    i = 0
    chunk_list = []  # list to add all the chunked text
    while i < len(text):
        chunk_list.append(text[i : i + chunk_size])  # Adding the chunked text to the list
        i = i + chunk_size - overlap
    return chunk_list