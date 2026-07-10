# Deployment Guide

## Prerequisites

- Docker & Docker Compose
- Domain name (for production)
- SSL certificate (for production)
- OpenAI API key
- Environment variables configured

## Local Development

### Using Docker Compose

```bash
# Clone repository
git clone https://github.com/prswami2-cmd/ai-knowledge-discovery.git
cd ai-knowledge-discovery

# Configure environment
cp .env.example .env
# Edit .env with your API keys

# Start services
docker-compose up -d

# Check services
docker-compose ps

# View logs
docker-compose logs -f backend

# Stop services
docker-compose down
```

### Local Setup (Without Docker)

#### Backend

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env

# Initialize database
alembic upgrade head

# Run server
uvicorn app.main:app --reload --port 8000
```

#### Frontend

```bash
cd frontend

# Install dependencies
npm install

# Configure environment
cp .env.example .env
# Edit .env

# Start development server
npm start
```

## Production Deployment

### Using Docker

```bash
# Build images
docker-compose -f docker-compose.yml -f docker-compose.prod.yml build

# Start services
docker-compose -f docker-compose.yml -f docker-compose.prod.yml up -d
```

### Environment Variables (Production)

Ensure these are set:

```env
FASTAPI_ENV=production
DEBUG=false
OPENAI_API_KEY=your_key
SECRET_KEY=your_secret_key_very_secure
DATABASE_URL=postgresql://user:password@host:5432/db
WEAVIATE_URL=http://weaviate:8080
REDIS_URL=redis://redis:6379
FRONTEND_URL=https://your-domain.com
```

### SSL/TLS Configuration

Uncomment HTTPS redirect in `nginx.conf`:

```nginx
server {
    listen 80;
    server_name _;
    return 301 https://$host$request_uri;
}
```

Add SSL certificate paths and configure HTTPS.

### Database Migrations

```bash
# Run migrations
docker-compose exec backend alembic upgrade head

# Create new migration
docker-compose exec backend alembic revision --autogenerate -m "Description"
```

### Backup & Recovery

#### Backup Database

```bash
docker-compose exec postgres pg_dump -U kda_user -d kda_db > backup.sql
```

#### Restore Database

```bash
cat backup.sql | docker-compose exec -T postgres psql -U kda_user -d kda_db
```

#### Backup Weaviate

```bash
curl http://localhost:8080/v1/backups/filesystem?backup=kda_backup
```

## Monitoring

### Health Checks

```bash
# Check backend
curl http://localhost:8000/health

# Check Weaviate
curl http://localhost:8080/v1/meta

# Check PostgreSQL
docker-compose exec postgres pg_isready -U kda_user
```

### Logs

```bash
# View all logs
docker-compose logs

# View service logs
docker-compose logs backend
docker-compose logs frontend
docker-compose logs postgres

# Follow logs
docker-compose logs -f

# Last 100 lines
docker-compose logs --tail=100
```

### Performance Monitoring

```bash
# Check resource usage
docker stats

# Check database connections
docker-compose exec postgres psql -U kda_user -d kda_db -c "SELECT count(*) FROM pg_stat_activity;"
```

## Troubleshooting

### Common Issues

#### Port Already in Use

```bash
# Find process using port 8000
lsof -i :8000

# Kill process
kill -9 <PID>
```

#### Database Connection Error

```bash
# Check database is running
docker-compose ps postgres

# Check database logs
docker-compose logs postgres

# Restart database
docker-compose restart postgres
```

#### Weaviate Connection Error

```bash
# Check Weaviate is running
curl http://localhost:8080/v1/meta

# Check Weaviate logs
docker-compose logs weaviate
```

#### Out of Disk Space

```bash
# Check disk usage
df -h

# Clean Docker
docker system prune -a

# Remove old volumes
docker volume prune
```

## Scaling

### Horizontal Scaling

Use Docker Swarm or Kubernetes for production scaling:

```bash
# Initialize Docker Swarm
docker swarm init

# Deploy stack
docker stack deploy -c docker-compose.yml kda

# Scale backend
docker service scale kda_backend=3
```

### Load Balancing

Nginx is configured as reverse proxy. For multiple backends, update `nginx.conf`:

```nginx
upstream backend {
    server backend:8000;
    server backend2:8000;
    server backend3:8000;
}
```

## Security

### API Keys

- Store in `.env` (never commit)
- Use strong `SECRET_KEY`
- Rotate keys regularly

### Database

- Use strong passwords
- Enable SSL for connections
- Regular backups
- Restricted network access

### CORS

Update `FRONTEND_URL` to restrict origins:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.FRONTEND_URL],
    ...
)
```

## Maintenance

### Regular Tasks

- Check logs for errors
- Monitor disk space
- Update dependencies
- Review API usage
- Backup database
- Test disaster recovery

### Updates

```bash
# Pull latest code
git pull origin main

# Rebuild images
docker-compose build

# Restart services
docker-compose restart
```
