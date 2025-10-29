from weasyprint import HTML, CSS
from jinja2 import Environment, FileSystemLoader
import os
import sys
from datetime import datetime
from models.form_model import HandoverForm


def get_template_dir():
    """Get template directory path, works for dev and PyInstaller"""
    if getattr(sys, 'frozen', False):
        # Running as compiled executable
        base_path = sys._MEIPASS
        return os.path.join(base_path, 'templates')
    else:
        # Running in development
        return os.path.join(os.path.dirname(__file__), '..', 'templates')


def format_datetime(datetime_str: str) -> str:
    """
    Format ISO 8601 datetime string to readable format

    Args:
        datetime_str: ISO 8601 format (e.g., "2025-10-29T06:05")

    Returns:
        Readable format (e.g., "October 29, 2025 at 06:05 AM")
    """
    try:
        # Parse ISO 8601 format
        dt = datetime.fromisoformat(datetime_str)
        # Format to readable string
        return dt.strftime("%B %d, %Y at %I:%M %p")
    except (ValueError, AttributeError):
        # If parsing fails, just replace T with space
        return datetime_str.replace('T', ' ')


def generate_pdf(form_data: HandoverForm) -> bytes:
    """
    Generate PDF from handover form data

    Args:
        form_data: HandoverForm object containing all form data

    Returns:
        bytes: PDF file content as bytes
    """
    # Get template directory
    template_dir = get_template_dir()

    # Load Jinja2 template
    env = Environment(loader=FileSystemLoader(template_dir))

    # Register custom filter for datetime formatting
    env.filters['format_datetime'] = format_datetime

    template = env.get_template('pdf_template.html')

    # Convert form data to dict
    form_dict = form_data.dict() if hasattr(form_data, 'dict') else form_data.model_dump()

    # Render HTML with form data
    html_content = template.render(form=form_dict)

    # Path to CSS file
    css_path = os.path.join(template_dir, 'pdf_styles.css')

    # Convert to PDF
    pdf = HTML(string=html_content).write_pdf(
        stylesheets=[CSS(css_path)] if os.path.exists(css_path) else []
    )

    return pdf


def save_pdf_to_file(pdf_bytes: bytes, filename: str, output_dir: str = "./output/generated_pdfs") -> str:
    """
    Save PDF bytes to file

    Args:
        pdf_bytes: PDF content as bytes
        filename: Name of the file to save
        output_dir: Directory to save PDF

    Returns:
        str: Full path to saved PDF file
    """
    os.makedirs(output_dir, exist_ok=True)
    filepath = os.path.join(output_dir, filename)

    with open(filepath, 'wb') as f:
        f.write(pdf_bytes)

    return filepath
