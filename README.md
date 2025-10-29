# Shift Handover Form PDF Generator

Professional web-based application for generating PDF shift handover forms with digital signatures.

## Features

- Web-based form interface with 6 comprehensive sections
- Digital signature capture using HTML5 Canvas
- PDF generation with professional formatting
- Draft save/load functionality
- RESTful API backend
- SQLite database for draft storage
- Responsive design for desktop and mobile

## Requirements

- Python 3.11 or higher
- pip (Python package manager)
- Modern web browser (Chrome, Firefox, Safari, Edge)

## Installation

### 1. Clone or Download the Project

```bash
cd small_project
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

**Linux/Mac:**
```bash
source venv/bin/activate
```

**Windows:**
```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment (Optional)

Copy `.env.example` to `.env` and customize settings:

```bash
cp .env.example .env
```

### 6. Initialize Database

The database will be automatically created on first run.

## Running the Application

### Start the Server

```bash
cd backend
python main.py
```

Or using uvicorn directly:

```bash
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

### Access the Application

Open your web browser and navigate to:

```
http://localhost:8000
```

## Usage

### Generating a PDF

1. Fill in the form sections:
   - **General Information**: Date/time, shift selection, operator names
   - **System Status**: VMS status, camera counts, network status
   - **Current Incidents**: Add incidents with ID, description, priority, status
   - **Client Directives**: Add client requests with details and due dates
   - **Pending Tasks**: List scheduled tasks, pending reports, follow-ups
   - **Additional Notes**: Special events, safety concerns, operator notes
   - **Signatures**: Draw digital signatures for both operators

2. Click "Generate PDF" to download the completed form

### Saving a Draft

1. Fill in the form (required fields must be completed)
2. Click "Save Draft" to save progress
3. Note the Draft ID for later retrieval

### Loading a Draft

Use the API endpoint to load a saved draft:

```
GET http://localhost:8000/api/load-draft/{draft_id}
```

## API Documentation

Access the interactive API documentation at:

```
http://localhost:8000/docs
```

### Available Endpoints

- `GET /` - Main form page
- `GET /api/health` - Health check
- `POST /api/generate-pdf` - Generate PDF from form data
- `POST /api/save-draft` - Save form draft
- `GET /api/load-draft/{draft_id}` - Load saved draft
- `GET /api/drafts` - List all drafts

## Project Structure

```
small_project/
├── backend/
│   ├── models/
│   │   ├── __init__.py
│   │   └── form_model.py          # Pydantic models
│   ├── routers/
│   │   ├── __init__.py
│   │   └── form_router.py         # API endpoints
│   ├── services/
│   │   ├── __init__.py
│   │   └── pdf_service.py         # PDF generation
│   ├── templates/
│   │   ├── pdf_template.html      # PDF HTML template
│   │   └── pdf_styles.css         # PDF styling
│   ├── config.py                  # Configuration
│   ├── database.py                # Database setup
│   └── main.py                    # FastAPI app
├── frontend/
│   ├── css/
│   │   └── styles.css             # Frontend styles
│   ├── js/
│   │   └── form-handler.js        # Form logic
│   └── index.html                 # Main form page
├── data/                          # Database storage (auto-created)
├── output/                        # Generated PDFs (auto-created)
├── tests/                         # Unit and integration tests
├── requirements.txt               # Python dependencies
├── .env.example                   # Environment template
├── .gitignore                     # Git ignore rules
└── README.md                      # This file
```

## Testing

Run the test suite:

```bash
pytest
```

Run with coverage:

```bash
pytest --cov=backend tests/
```

## Development

### Running in Development Mode

```bash
uvicorn backend.main:app --reload
```

The `--reload` flag enables auto-restart on code changes.

### Adding New Features

1. Update models in `backend/models/form_model.py`
2. Modify PDF template in `backend/templates/pdf_template.html`
3. Update frontend form in `frontend/index.html`
4. Add tests in `tests/` directory

## Troubleshooting

### WeasyPrint Installation Issues

WeasyPrint requires system dependencies. If installation fails:

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install python3-dev python3-pip python3-setuptools python3-wheel python3-cffi libcairo2 libpango-1.0-0 libpangocairo-1.0-0 libgdk-pixbuf2.0-0 libffi-dev shared-mime-info
```

**macOS:**
```bash
brew install cairo pango gdk-pixbuf libffi
```

**Windows:**
Follow the GTK+ installation guide at: https://weasyprint.readthedocs.io/en/stable/install.html

### Port Already in Use

If port 8000 is in use, specify a different port:

```bash
uvicorn backend.main:app --port 8001
```

### Database Issues

Delete the database file and restart to recreate:

```bash
rm data/database.db
python backend/main.py
```

## Security Considerations

- **Production Deployment**: Configure proper CORS origins in `.env`
- **HTTPS**: Always use HTTPS in production
- **Signatures**: Current implementation captures signatures as images (not legally binding e-signatures)
- **Input Validation**: Both client-side and server-side validation implemented

## Performance

- PDF generation: < 2 seconds for typical forms
- Supports concurrent requests
- Database indexing on timestamps
- Async API endpoints

## License

This project is provided as-is for shift handover documentation purposes.

## Support

For issues or questions, please check:
- API documentation at `/docs`
- Health endpoint at `/api/health`
- Browser console for frontend errors

## Contributing

1. Create feature branch
2. Make changes
3. Add tests
4. Submit pull request

## Changelog

### Version 1.0.0 (Initial Release)
- Complete shift handover form with 6 sections
- PDF generation with WeasyPrint
- Digital signature capture
- Draft save/load functionality
- SQLite database storage
- RESTful API
- Responsive web interface
