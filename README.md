# AI Knowledge Discovery & Decision Assistant

A comprehensive full-stack application for intelligent document analysis, semantic search, conflict detection, and decision support.

## Features

✅ **Document Management**
- Upload multiple document types (PDF, DOCX, TXT, PPTX)
- Automatic chunking and preprocessing
- Entity extraction and metadata tracking

✅ **Semantic Understanding**
- Vector embeddings using state-of-the-art models
- Semantic search across all documents
- Citation tracking for every result

✅ **Advanced Analysis**
- Conflict detection and highlighting
- Information synthesis and summarization
- Decision recommendations
- Executive summary generation

✅ **User Interface**
- React-based frontend with TypeScript
- Real-time search and filtering
- Source document citations
- Interactive decision dashboard

## Tech Stack

### Backend
- **Framework**: FastAPI (Python 3.10+)
- **Vector DB**: Weaviate (semantic search)
- **LLM**: OpenAI GPT-4 / Claude
- **Document Processing**: LangChain, PyPDF2, python-docx
- **Database**: PostgreSQL (metadata)
- **Task Queue**: Celery (async processing)

### Frontend
- **Framework**: React 18 + TypeScript
- **State Management**: Redux Toolkit
- **UI Components**: Material-UI (MUI)
- **HTTP Client**: Axios
- **Styling**: Tailwind CSS

### Infrastructure
- **Containerization**: Docker & Docker Compose
- **Reverse Proxy**: Nginx
- **Cache**: Redis

## Quick Start

### Prerequisites
- Docker & Docker Compose
- Node.js 18+ (for local development)
- Python 3.10+ (for local backend development)

### Docker Compose (Recommended)

```bash
# Clone repository
git clone https://github.com/prswami2-cmd/ai-knowledge-discovery.git
cd ai-knowledge-discovery

# Configure environment
cp .env.example .env
# Edit .env with your OpenAI API key

# Start all services
docker-compose up -d

# Access application
Frontend: http://localhost:3000
Backend API: http://localhost:8000
API Docs: http://localhost:8000/docs
Weaviate: http://localhost:8080
```

### Local Development

#### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env
# Edit .env with your settings

# Start PostgreSQL, Weaviate, Redis separately or use docker-compose
alembic upgrade head
uvicorn app.main:app --reload --port 8000
```

#### Frontend
```bash
cd frontend
npm install

cp .env.example .env
# Edit .env

npm start
```

## API Endpoints

### Document Management
- `POST /api/documents/upload` - Upload documents
- `GET /api/documents` - List documents
- `GET /api/documents/{id}` - Get document details
- `DELETE /api/documents/{id}` - Delete document

### Search & Retrieval
- `POST /api/search` - Semantic search across documents
- `POST /api/search/advanced` - Advanced search with filters
- `GET /api/search/citations/{doc_id}` - Get citations for document

### Analysis
- `POST /api/analysis/conflicts` - Detect conflicting statements
- `POST /api/analysis/summary` - Generate summary
- `POST /api/analysis/recommendations` - Get decision recommendations
- `POST /api/analysis/executive-summary` - Generate executive summary

### Insights
- `GET /api/insights/overview` - Document collection overview
- `GET /api/insights/entities` - Extracted entities
- `GET /api/insights/relationships` - Entity relationships

## Project Structure

```
ai-knowledge-discovery/
├── backend/                    # FastAPI application
│   ├── app/
│   │   ├── api/
│   │   │   ├── routes/
│   │   │   │   ├── documents.py
│   │   │   │   ├── search.py
│   │   │   │   ├── analysis.py
│   │   │   │   └── insights.py
│   │   │   └── dependencies.py
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   ├── security.py
│   │   │   └── constants.py
│   │   ├── db/
│   │   │   ├── models.py
│   │   │   ├── database.py
│   │   │   └── migrations/
│   │   ├── services/
│   │   │   ├── document_service.py
│   │   │   ├── embedding_service.py
│   │   │   ├── search_service.py
│   │   │   ├── analysis_service.py
│   │   │   └── llm_service.py
│   │   ├── utils/
│   │   │   ├── document_processor.py
│   │   │   ├── chunking.py
│   │   │   └── validators.py
│   │   └── main.py
│   ├── tests/
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env.example
├── frontend/                   # React application
│   ├── src/
│   │   ├── components/
│   │   │   ├── DocumentUpload/
│   │   │   ├── SearchInterface/
│   │   │   ├── ResultsViewer/
│   │   │   ├── ConflictViewer/
│   │   │   ├── SummaryPanel/
│   │   │   └── RecommendationPanel/
│   │   ├── pages/
│   │   │   ├── Dashboard.tsx
│   │   │   ├── Documents.tsx
│   │   │   ├── Search.tsx
│   │   │   ├── Analysis.tsx
│   │   │   └── Insights.tsx
│   │   ├── services/
│   │   │   └── api.ts
│   │   ├── store/
│   │   │   ├── slices/
│   │   │   └── store.ts
│   │   ├── App.tsx
│   │   └── index.tsx
│   ├── package.json
│   ├── tsconfig.json
│   ├── Dockerfile
│   └── .env.example
├── docker-compose.yml
├── nginx.conf
└── .env.example
```

## Database Schema

### Main Tables
- `documents` - Uploaded documents and metadata
- `chunks` - Document segments with embeddings
- `entities` - Extracted entities and relationships
- `analyses` - Analysis results (conflicts, summaries, etc.)
- `users` - User accounts and permissions

## Configuration

See `.env.example` for all available configuration options.

### Key Environment Variables
- `OPENAI_API_KEY` - Your OpenAI API key
- `WEAVIATE_URL` - Weaviate vector database URL
- `DATABASE_URL` - PostgreSQL connection string
- `FRONTEND_URL` - Frontend application URL

## Usage Guide

### 1. Upload Documents
1. Navigate to the Documents page
2. Click "Upload Documents"
3. Select multiple files (PDF, DOCX, TXT, PPTX)
4. Add optional tags and categories
5. Click "Upload" to process

### 2. Search & Retrieve
1. Go to Search page
2. Enter your query (natural language)
3. View results with source citations
4. Click on citations to view source documents
5. Filter by document type, date range, or tags

### 3. Analyze for Conflicts
1. Select documents or use current search results
2. Click "Detect Conflicts"
3. View conflicting statements side-by-side
4. See which documents contain each statement

### 4. Generate Summaries
1. Select documents or search results
2. Click "Generate Summary"
3. Choose summary type (brief, detailed, executive)
4. View summary with citations

### 5. Get Recommendations
1. Specify your decision context
2. Click "Get Recommendations"
3. View AI-generated recommendations
4. See supporting evidence from documents

## Development

### Running Tests

```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test
```

### Code Quality

```bash
# Backend
cd backend
flake8 app/
black app/
isort app/

# Frontend
cd frontend
npm run lint
npm run format
```

## Troubleshooting

### Vector Database Connection Issues
```bash
curl http://localhost:8080/v1/meta
```

### LLM API Errors
- Verify `OPENAI_API_KEY` is set correctly
- Check API rate limits and quota
- Review error logs in backend container

### Frontend Build Issues
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
npm start
```

## Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Commit changes: `git commit -m 'Add amazing feature'`
4. Push to branch: `git push origin feature/amazing-feature`
5. Open a Pull Request

## License

MIT License - see LICENSE file for details

## Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Check API documentation at `http://localhost:8000/docs` (Swagger UI)
- Review ReDoc at `http://localhost:8000/redoc`

---

**Built with ❤️ for intelligent decision-making**
