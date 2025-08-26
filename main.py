from fastapi import FastAPI, Query
from fastapi.responses import FileResponse, JSONResponse
from PIL import Image, ImageDraw, ImageFont
import requests
import uuid, os
from io import BytesIO

app = FastAPI()
TMP_DIR = "/tmp"
os.makedirs(TMP_DIR, exist_ok=True)

def add_watermark(img: Image.Image, text="ABBAS AI"):
    try:
        font = ImageFont.truetype("DejaVuSans.ttf", 40)
    except:
        font = ImageFont.load_default()

    draw = ImageDraw.Draw(img)
    w, h = img.size
    text_w, text_h = draw.textsize(text, font=font)

    # bottom-center
    x = (w - text_w) // 2
    y = h - text_h - 20

    draw.text((x, y), text, fill=(255, 255, 255, 200), font=font)
    return img

@app.get("/")
def home():
    return {"message": "ABBAS AI Watermark API is running!"}

@app.get("/watermark")
def watermark_api(url: str = Query(..., description="Image URL")):
    try:
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        img = Image.open(BytesIO(resp.content)).convert("RGB")
    except Exception as e:
        return JSONResponse(content={"error": f"Failed to fetch image: {e}"}, status_code=400)

    watermarked = add_watermark(img, "ABBAS AI")

    filename = f"{uuid.uuid4().hex}.jpg"
    out_path = os.path.join(TMP_DIR, filename)
    watermarked.save(out_path, "JPEG")

    return FileResponse(out_path, media_type="image/jpeg", filename="watermarked.jpg")