"""
PDF to DOCX Converter - Vercel Serverless Function
"""

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import Response, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pdf2docx import Converter
from pypdf import PdfReader
import tempfile
import os
import io

app = FastAPI()

# CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/health")
async def health():
    """Health check endpoint"""
    return {"status": "ok", "service": "PDF to DOCX Converter"}

@app.post("/api/convert")
async def convert_pdf(file: UploadFile = File(...)):
    """
    Convert PDF to DOCX
    Returns the DOCX file directly
    """
    
    # Validate file type
    if not file.filename.lower().endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")
    
    # Read file content
    content = await file.read()
    
    # Check file size (max 10MB for serverless)
    if len(content) > 10 * 1024 * 1024:
        raise HTTPException(
            status_code=400, 
            detail="File too large. Maximum size is 10MB for serverless conversion. For larger files, use the self-hosted version."
        )
    
    # Create temp files
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_pdf:
        tmp_pdf.write(content)
        pdf_path = tmp_pdf.name
    
    docx_path = pdf_path.replace(".pdf", ".docx")
    
    try:
        # Get PDF info for validation
        try:
            reader = PdfReader(pdf_path)
            page_count = len(reader.pages)
            
            # Limit pages for serverless (timeout prevention)
            if page_count > 50:
                raise HTTPException(
                    status_code=400,
                    detail=f"PDF has {page_count} pages. Maximum is 50 pages for serverless conversion."
                )
        except Exception as e:
            raise HTTPException(status_code=400, detail=f"Invalid PDF file: {str(e)}")
        
        # Convert PDF to DOCX
        cv = Converter(pdf_path)
        cv.convert(docx_path)
        cv.close()
        
        # Read the converted file
        with open(docx_path, "rb") as f:
            docx_content = f.read()
        
        # Generate output filename
        output_filename = file.filename.rsplit('.', 1)[0] + '.docx'
        
        # Return the DOCX file
        return Response(
            content=docx_content,
            media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            headers={
                "Content-Disposition": f'attachment; filename="{output_filename}"',
                "X-Pages-Converted": str(page_count)
            }
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Conversion failed: {str(e)}")
    
    finally:
        # Cleanup temp files
        if os.path.exists(pdf_path):
            os.unlink(pdf_path)
        if os.path.exists(docx_path):
            os.unlink(docx_path)

# For local testing
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
