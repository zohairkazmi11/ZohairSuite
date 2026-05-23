import fitz  # PyMuPDF
from PIL import Image

class PDFReader:
    def __init__(self, path):
        self.doc = fitz.open(path)
        self.page_count = len(self.doc)
        self.current_page = 0

    def get_page_image(self, page_number, zoom=2):
        page = self.doc.load_page(page_number)
        mat = fitz.Matrix(zoom, zoom)
        pix = page.get_pixmap(matrix=mat)
        img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
        return img

    def next_page(self):
        if self.current_page < self.page_count - 1:
            self.current_page += 1
        return self.get_page_image(self.current_page)

    def prev_page(self):
        if self.current_page > 0:
            self.current_page -= 1
        return self.get_page_image(self.current_page)