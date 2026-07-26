import io
from typing import List
import json
import base64
import urllib.request
from PIL import Image
import numpy as np
from fastapi import FastAPI, Request, File, UploadFile
from fastapi import FastAPI, File, Form, HTTPException
from pydantic import BaseModel

TEMPLATE="Happy!"

app = FastAPI()

@app.on_event("startup")
def load_modules():
  global TEMPLATE

@app.post("/temp/dummy")
async def return_text(
  prompt: str = None, ):
  
  return_text = TEMPLATE
  return_prompt = prompt
  return {"template": return_text, 
          "prompt": return_prompt}