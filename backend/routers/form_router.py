from fastapi import APIRouter, HTTPException, Depends
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
import io
from datetime import datetime

from models.form_model import HandoverForm
from services.pdf_service import generate_pdf
from database import save_draft, load_draft, get_all_drafts, get_db

router = APIRouter(prefix="/api", tags=["forms"])


@router.post("/generate-pdf")
async def generate_handover_pdf(form: HandoverForm):
    """
    Generate PDF from handover form data

    Args:
        form: HandoverForm containing all form data

    Returns:
        StreamingResponse: PDF file download
    """
    try:
        # Generate PDF
        pdf_bytes = generate_pdf(form)

        # Create filename with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"shift_handover_{timestamp}.pdf"

        # Return as streaming response
        return StreamingResponse(
            io.BytesIO(pdf_bytes),
            media_type="application/pdf",
            headers={
                "Content-Disposition": f'attachment; filename="{filename}"'
            }
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate PDF: {str(e)}")


@router.post("/save-draft")
async def save_form_draft(form: HandoverForm, db: Session = Depends(get_db)):
    """
    Save form draft to database

    Args:
        form: HandoverForm data to save
        db: Database session

    Returns:
        dict: Draft ID and success message
    """
    try:
        form_dict = form.dict() if hasattr(form, 'dict') else form.model_dump()
        draft_id = save_draft(form_dict, db)
        return {
            "draft_id": draft_id,
            "message": "Draft saved successfully"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to save draft: {str(e)}")


@router.get("/load-draft/{draft_id}")
async def load_form_draft(draft_id: int, db: Session = Depends(get_db)):
    """
    Load form draft from database

    Args:
        draft_id: ID of draft to load
        db: Database session

    Returns:
        dict: Form data
    """
    try:
        draft = load_draft(draft_id, db)
        if not draft:
            raise HTTPException(status_code=404, detail="Draft not found")
        return draft
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to load draft: {str(e)}")


@router.get("/drafts")
async def list_drafts(db: Session = Depends(get_db)):
    """
    List all saved drafts

    Args:
        db: Database session

    Returns:
        list: List of draft metadata
    """
    try:
        drafts = get_all_drafts(db)
        return {"drafts": drafts}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to list drafts: {str(e)}")


@router.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "Shift Handover PDF Generator"}
