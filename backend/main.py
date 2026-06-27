import os
import io
import time
from typing import Optional
from datetime import datetime

from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import StreamingResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from PIL import Image
from rembg import remove

# === FastAPI App ===
app = FastAPI(
    title="Background Remover API",
    description="Open-source AI background removal powered by rembg (ONNX Runtime)",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    openapi_url="/api/openapi.json",
)

# === CORS ===
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# === Constants ===
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB
ALLOWED_TYPES = {"image/png", "image/jpeg", "image/jpg", "image/webp", "image/gif"}

# === In-memory stats (not persistent, just for demo) ===
stats = {
    "total_processed": 0,
    "total_errors": 0,
    "start_time": datetime.utcnow().isoformat(),
}

# === Health Check ===
@app.get("/health")
def health_check():
    return {"status": "ok", "service": "background-remover", "version": "1.0.0"}

# === Stats ===
@app.get("/stats")
def get_stats():
    return stats

# === Remove Background Endpoint ===
@app.post("/remove-bg")
async def remove_background_api(
    file: UploadFile = File(...),
    alpha_matting: bool = False,
    alpha_matting_foreground_threshold: int = 240,
    alpha_matting_background_threshold: int = 10,
    alpha_matting_erode_size: int = 10,
):
    start_time = time.time()
    
    # Validate file type
    if file.content_type not in ALLOWED_TYPES:
        stats["total_errors"] += 1
        raise HTTPException(
            status_code=400,
            detail=f"Invalid file type: {file.content_type}. Allowed: PNG, JPG, WebP, GIF"
        )
    
    # Read file content
    try:
        contents = await file.read()
    except Exception:
        stats["total_errors"] += 1
        raise HTTPException(status_code=400, detail="Failed to read uploaded file")
    
    # Check size
    if len(contents) > MAX_FILE_SIZE:
        stats["total_errors"] += 1
        raise HTTPException(status_code=400, detail="File too large. Maximum size: 10MB")
    
    # Process image
    try:
        input_image = Image.open(io.BytesIO(contents))
        
        # Convert to RGB if necessary (rembg works with RGBA)
        if input_image.mode not in ("RGBA", "RGB"):
            input_image = input_image.convert("RGB")
        
        # Remove background using rembg
        output_image = remove(
            input_image,
            alpha_matting=alpha_matting,
            alpha_matting_foreground_threshold=alpha_matting_foreground_threshold,
            alpha_matting_background_threshold=alpha_matting_background_threshold,
            alpha_matting_erode_size=alpha_matting_erode_size,
        )
        
        # Save to PNG in memory
        output_buffer = io.BytesIO()
        output_image.save(output_buffer, format="PNG")
        output_buffer.seek(0)
        
        processing_time = round(time.time() - start_time, 3)
        stats["total_processed"] += 1
        
        # Return as streaming response
        response = StreamingResponse(
            output_buffer,
            media_type="image/png",
            headers={
                "Content-Disposition": f'attachment; filename="no-bg-{file.filename.rsplit(".", 1)[0]}.png"',
                "X-Processing-Time": str(processing_time),
                "X-Total-Processed": str(stats["total_processed"]),
            }
        )
        return response
        
    except Exception as e:
        stats["total_errors"] += 1
        raise HTTPException(status_code=500, detail=f"Processing failed: {str(e)}")

# === Root ===
@app.get("/")
def root():
    return {
        "service": "Background Remover API",
        "version": "1.0.0",
        "endpoints": {
            "health": "/health",
            "remove_background": "POST /remove-bg",
            "stats": "/stats",
        },
        "docs": "/docs",
    }

# === Serve static files (frontend build) ===
# In production, the frontend build is served from ../dist
static_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "dist")
if os.path.exists(static_dir):
    app.mount("/", StaticFiles(directory=static_dir, html=True), name="static")
