import io
from typing import List
import json
import base64
import urllib.request
from PIL import Image
import numpy as np
import io
import base64
from fastapi import FastAPI, Request, File, UploadFile
from fastapi import FastAPI, File, Form, HTTPException
from pydantic import BaseModel

TEMPLATE="Happy!"

def read_image(bin_data, size=(224, 224)):
    """画像を読み込む（PIL版）

    Arguments:
        bin_data {bytes} -- 画像のバイナリデータ

    Keyword Arguments:
        size {tuple} -- リサイズしたい画像サイズ (default: {(224, 224)})

    Returns:
        numpy.array -- 画像 (RGB)
    """
    # バイナリ → PIL Image
    img = Image.open(io.BytesIO(bin_data.read()))

    # RGB に統一（PIL は自動で BGR ではなく RGB）
    img = img.convert("RGB")

    # 必要ならリサイズ
    if size is not None:
        img = img.resize(size)

    # numpy array に変換
    return np.array(img)

class ImagePayload(BaseModel):
    prompt: str
    files: str  # base64

app = FastAPI()

@app.on_event("startup")
def load_modules():
  global TEMPLATE

@app.post("/temp/dummy")
async def return_text(
  payload: ImagePayload):
  img_bytes = base64.b64decode(payload.files)
  img = Image.open(io.BytesIO(img_bytes))
  img = img.convert("RGB")
  w, h = img.size
  img_array = np.array(img)
  return_img = base64.b64encode(img.tobytes()).decode()
  
  return_text = TEMPLATE
  return_prompt = payload.prompt
  return {"template": return_text, 
          "prompt": payload.prompt,
          "return_img": return_img,
          "img_height": h,
          "img_width": w}
