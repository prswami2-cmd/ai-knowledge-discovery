# Contributing to AI Knowledge Discovery & Decision Assistant

Thank you for your interest in contributing! This document provides guidelines and instructions for contributing.

## Code of Conduct

- Be respectful and inclusive
- Provide constructive feedback
- Focus on the code, not the person
- Help others learn and grow

## How to Contribute

### Reporting Bugs

1. Check if bug already exists
2. Create issue with:
   - Clear title
   - Detailed description
   - Steps to reproduce
   - Expected vs actual behavior
   - Screenshots/logs if applicable

### Suggesting Features

1. Check existing issues/discussions
2. Create issue with:
   - Clear title
   - Detailed description
   - Use cases
   - Potential implementation

### Pull Requests

1. Fork repository
2. Create feature branch: `git checkout -b feature/amazing-feature`
3. Make changes
4. Write/update tests
5. Update documentation
6. Commit: `git commit -m "feat: add amazing feature"`
7. Push: `git push origin feature/amazing-feature`
8. Open Pull Request

## Development Setup

See DEVELOPMENT.md for detailed setup instructions.

## Code Style

### Backend (Python)

- Follow PEP 8
- Use type hints
- Max line length: 100
- Format with Black
- Sort imports with isort

```bash
black app/
isort app/
flake8 app/
```

### Frontend (TypeScript)

- Use TypeScript strictly
- Follow ESLint rules
- Use Prettier for formatting
- Write JSDoc comments

```bash
npm run lint
npm run format
```

## Testing

### Backend Tests

```bash
cd backend
pytest
pytest --cov=app
```

### Frontend Tests

```bash
cd frontend
npm test
npm test -- --coverage
```

### Requirements

- Minimum 70% code coverage
- All tests must pass
- No console errors/warnings

## Documentation

- Update README.md for user-facing changes
- Update DEVELOPMENT.md for developer changes
- Add docstrings to new functions
- Include examples for complex features
- Update API docs if endpoints change

## Review Process

1. Automated checks must pass
2. Code review by maintainers
3. Approval required before merge
4. Merge to main branch

## Commit Messages

Use conventional commits:

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Types

- `feat` - New feature
- `fix` - Bug fix
- `docs` - Documentation
- `style` - Code style
- `refactor` - Code refactoring
- `test` - Tests
- `chore` - Maintenance

### Examples

```
feat(documents): add PDF text extraction

Implement text extraction from PDF files
using PyPDF2 library.

Closes #123
```

```
fix(search): handle empty query strings

Fix NullPointerException when search query
is empty. Add input validation.

Fixes #456
```

## Questions?

- Check documentation
- Search existing issues
- Open new issue
- Start discussion

Thank you for contributing!
