import io
import base64
from typing import List
from fastapi import FastAPI
from pydantic import BaseModel
from PIL import Image
import numpy as np
from fastapi import HTTPException
import fitz  # PyMuPDF

TEMPLATE = "Happy!"

class PdfPayload(BaseModel):
    prompt: str
    files: str  # base64 PDF

app = FastAPI()

@app.on_event("startup")
def load_modules():
    global TEMPLATE

@app.post("/temp/dummy")
async def pdf_to_png(payload: PdfPayload):
    # --- Base64 PDF をデコード ---
    try:
        pdf_bytes = base64.b64decode(payload.files)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid base64 PDF data")

    # --- PDF を PyMuPDF で開く ---
    try:
        doc = fitz.open(stream=pdf_bytes, filetype="pdf")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to open PDF: {e}")

    if doc.page_count == 0:
        raise HTTPException(status_code=400, detail="PDF contains no pages")

    # --- 1ページ目を画像化 ---
    page = doc.load_page(0)
    pix = page.get_pixmap(dpi=200)  # DPI を上げると高画質になる

    # --- PNG バイト列に変換 ---
    png_bytes = pix.tobytes("png")

    # --- Base64 に変換 ---
    png_base64 = base64.b64encode(png_bytes).decode()

    # --- 画像サイズ ---
    w = pix.width
    h = pix.height
    
    return {
        "template": TEMPLATE,
        "prompt": payload.prompt,
        "png_base64": png_base64,
        "img_width": w,
        "img_height": h,
        "pages": doc.page_count
    }
