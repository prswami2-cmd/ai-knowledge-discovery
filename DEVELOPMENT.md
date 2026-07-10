# Development Guide

## Getting Started

### Prerequisites

- Python 3.10+
- Node.js 18+
- Docker & Docker Compose
- Git

### Initial Setup

```bash
# Clone repository
git clone https://github.com/prswami2-cmd/ai-knowledge-discovery.git
cd ai-knowledge-discovery

# Start with Docker Compose
cp .env.example .env
# Edit .env with your OpenAI API key
docker-compose up -d
```

## Backend Development

### Project Structure

```
backend/
├── app/
│   ├── api/
│   │   ├── routes/
│   │   │   ├── documents.py
│   │   │   ├── search.py
│   │   │   ├── analysis.py
│   │   │   └── insights.py
│   │   └── dependencies.py
│   ├── core/
│   │   ├── config.py
│   │   ├── security.py
│   │   └── constants.py
│   ├── db/
│   │   ├── models.py
│   │   ├── database.py
│   │   └── migrations/
│   ├── services/
│   │   ├── document_service.py
│   │   ├── embedding_service.py
│   │   ├── search_service.py
│   │   ├── analysis_service.py
│   │   └── llm_service.py
│   ├── utils/
│   │   ├── document_processor.py
│   │   ├── chunking.py
│   │   └── validators.py
│   └── main.py
├── tests/
├── requirements.txt
└── Dockerfile
```

### Setting Up Backend

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment file
cp .env.example .env

# Initialize database
alembic upgrade head

# Run development server
uvicorn app.main:app --reload --port 8000
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app

# Run specific test
pytest tests/test_api.py -v
```

### Code Style

```bash
# Format code
black app/

# Sort imports
isort app/

# Lint code
flake8 app/
```

### Adding New Endpoints

1. Create route in `app/api/routes/`
2. Define request/response models
3. Add authentication checks
4. Write tests
5. Update API documentation

Example:

```python
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel

router = APIRouter(prefix="/api/example", tags=["example"])

class ExampleRequest(BaseModel):
    query: str

@router.post("")
async def example_endpoint(
    request: ExampleRequest,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    # Implementation
    return {"status": "success"}
```

## Frontend Development

### Project Structure

```
frontend/
├── src/
│   ├── components/
│   │   ├── DocumentUpload/
│   │   ├── SearchInterface/
│   │   ├── ConflictViewer/
│   │   ├── SummaryPanel/
│   │   └── RecommendationPanel/
│   ├── pages/
│   │   ├── Dashboard.tsx
│   │   ├── Documents.tsx
│   │   └── Analysis.tsx
│   ├── services/
│   │   └── api.ts
│   ├── store/
│   │   ├── slices/
│   │   │   ├── documentsSlice.ts
│   │   │   ├── searchSlice.ts
│   │   │   └── analysisSlice.ts
│   │   └── store.ts
│   ├── App.tsx
│   └── index.tsx
├── public/
├── package.json
└── tsconfig.json
```

### Setting Up Frontend

```bash
cd frontend

# Install dependencies
npm install

# Copy environment file
cp .env.example .env

# Start development server
npm start
```

### Running Tests

```bash
# Run tests
npm test

# Run with coverage
npm test -- --coverage
```

### Building for Production

```bash
# Build
npm run build

# Serve locally
npx serve -s build
```

### Code Style

```bash
# Lint
npm run lint

# Format
npm run format
```

### Adding New Components

1. Create component directory in `src/components/`
2. Create `.tsx` file with component
3. Create `.module.css` for styles
4. Export from index file

Example:

```typescript
import React from 'react';
import { Box, Typography } from '@mui/material';

interface MyComponentProps {
  title: string;
}

const MyComponent: React.FC<MyComponentProps> = ({ title }) => {
  return (
    <Box>
      <Typography variant="h6">{title}</Typography>
    </Box>
  );
};

export default MyComponent;
```

## Git Workflow

### Branching

```bash
# Create feature branch
git checkout -b feature/amazing-feature

# Commit changes
git commit -m "Add amazing feature"

# Push to branch
git push origin feature/amazing-feature

# Create Pull Request on GitHub
```

### Commit Message Format

```
<type>: <subject>

<body>

<footer>
```

Types: feat, fix, docs, style, refactor, test, chore

Example:
```
feat: add document upload endpoint

Implemented document upload with validation
and processing pipeline.

Closes #123
```

## Debugging

### Backend

```bash
# Enable debug mode
DEBUG=true uvicorn app.main:app --reload

# Check logs
docker-compose logs -f backend
```

### Frontend

```bash
# Open React DevTools
http://localhost:3000

# Browser console
F12

# Redux DevTools extension
https://github.com/reduxjs/redux-devtools-extension
```

## Performance Optimization

### Backend

- Use connection pooling
- Cache frequently accessed data
- Optimize database queries
- Implement pagination
- Use async/await properly

### Frontend

- Code splitting with React.lazy
- Memoization with React.memo
- Virtualization for large lists
- Image optimization
- Lazy load components

## Contributing

1. Fork repository
2. Create feature branch
3. Make changes
4. Write/update tests
5. Submit pull request

See CONTRIBUTING.md for guidelines.

## Resources

- FastAPI: https://fastapi.tiangolo.com/
- React: https://react.dev/
- Material-UI: https://mui.com/
- Redux Toolkit: https://redux-toolkit.js.org/
- PostgreSQL: https://www.postgresql.org/
- Weaviate: https://weaviate.io/
