# Cloud Deployment Guide

This guide covers deploying the Unified GEO + Local SEO System to various cloud platforms.

## 🚀 Vercel Deployment

Vercel is an excellent choice for serverless deployment of the API.

### Prerequisites

1. **Vercel Account**: Sign up at [vercel.com](https://vercel.com)
2. **Vercel CLI**: Install globally
   ```bash
   npm install -g vercel
   ```

### Deployment Steps

#### Option 1: Deploy via Vercel CLI

1. **Login to Vercel:**
   ```bash
   vercel login
   ```

2. **Set Environment Variables:**
   ```bash
   vercel env add OPENAI_API_KEY
   # Enter your OpenAI API key when prompted
   ```

3. **Deploy:**
   ```bash
   vercel
   ```

4. **Deploy to Production:**
   ```bash
   vercel --prod
   ```

#### Option 2: Deploy via GitHub Integration

1. **Push code to GitHub:**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin <your-github-repo-url>
   git push -u origin main
   ```

2. **Import to Vercel:**
   - Go to [vercel.com/new](https://vercel.com/new)
   - Import your GitHub repository
   - Add environment variable `OPENAI_API_KEY`
   - Deploy

### Vercel Configuration

The project includes:
- `vercel.json` - Vercel configuration
- `vercel_serverless.py` - Serverless-optimized API
- `api/index.py` - Serverless function entry point

### Environment Variables

Set these in Vercel dashboard:
- `OPENAI_API_KEY` - Your OpenAI API key (required)
- `DATABASE_PATH` - Optional, defaults to `/tmp/` for serverless

### API Endpoints

After deployment, your API will be available at:
```
https://your-project.vercel.app/api/geo/analyze
https://your-project.vercel.app/api/local-seo/track
https://your-project.vercel.app/health
```

## ☁️ Other Cloud Platforms

### AWS Lambda (Serverless)

1. **Install Serverless Framework:**
   ```bash
   npm install -g serverless
   ```

2. **Create `serverless.yml`:**
   ```yaml
   service: geo-local-seo

   provider:
     name: aws
     runtime: python3.12
     region: us-east-1
     environment:
       OPENAI_API_KEY: ${env:OPENAI_API_KEY}

   functions:
     api:
       handler: api_server.handler
       events:
         - http:
             path: /{proxy+}
             method: ANY
         - http:
             path: /
             method: ANY
   ```

3. **Deploy:**
   ```bash
   serverless deploy
   ```

### Google Cloud Run

1. **Create `Dockerfile`:**
   ```dockerfile
   FROM python:3.12-slim

   WORKDIR /app
   COPY requirements.txt .
   RUN pip install --no-cache-dir -r requirements.txt

   COPY . .

   CMD exec gunicorn --bind :$PORT --workers 1 --threads 8 --timeout 0 api_server:app
   ```

2. **Deploy:**
   ```bash
   gcloud run deploy geo-local-seo \
     --source . \
     --platform managed \
     --region us-central1 \
     --set-env-vars OPENAI_API_KEY=$OPENAI_API_KEY
   ```

### Heroku

1. **Create `Procfile`:**
   ```
   web: gunicorn api_server:app
   ```

2. **Create `runtime.txt`:**
   ```
   python-3.12.0
   ```

3. **Deploy:**
   ```bash
   heroku create your-app-name
   heroku config:set OPENAI_API_KEY=your_key
   git push heroku main
   ```

### Railway

1. **Install Railway CLI:**
   ```bash
   npm install -g @railway/cli
   ```

2. **Deploy:**
   ```bash
   railway login
   railway init
   railway up
   ```

3. **Set Environment Variables:**
   ```bash
   railway variables set OPENAI_API_KEY=your_key
   ```

### Render

1. **Create `render.yaml`:**
   ```yaml
   services:
     - type: web
       name: geo-local-seo
       env: python
       buildCommand: pip install -r requirements.txt
       startCommand: gunicorn api_server:app
       envVars:
         - key: OPENAI_API_KEY
           sync: false
   ```

2. **Deploy via Render Dashboard:**
   - Connect GitHub repository
   - Set environment variables
   - Deploy

## 🐳 Docker Deployment

### Create Dockerfile

```dockerfile
FROM python:3.12-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Expose port
EXPOSE 5000

# Run application
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "4", "--threads", "2", "api_server:app"]
```

### Build and Run

```bash
# Build image
docker build -t geo-local-seo .

# Run container
docker run -p 5000:5000 \
  -e OPENAI_API_KEY=your_key \
  geo-local-seo
```

### Docker Compose

Create `docker-compose.yml`:

```yaml
version: '3.8'

services:
  api:
    build: .
    ports:
      - "5000:5000"
    environment:
      - OPENAI_API_KEY=${OPENAI_API_KEY}
      - DATABASE_PATH=/app/data/monitoring.db
    volumes:
      - ./data:/app/data
    restart: unless-stopped
```

Run:
```bash
docker-compose up -d
```

## 📝 Environment Variables

Required:
- `OPENAI_API_KEY` - OpenAI API key (required)

Optional:
- `PORT` - Server port (default: 5000)
- `DEBUG` - Debug mode (default: False)
- `DATABASE_PATH` - Database file path
- `FLASK_ENV` - Flask environment

## 🔒 Security Considerations

1. **API Keys**: Never commit API keys to version control
2. **CORS**: Configure CORS appropriately for your domain
3. **Rate Limiting**: Consider adding rate limiting for production
4. **Database**: Use external database (PostgreSQL, etc.) for production
5. **HTTPS**: Always use HTTPS in production

## 📊 Monitoring

### Vercel Analytics
- Built-in analytics available in Vercel dashboard
- Function execution logs
- Performance metrics

### External Monitoring
- Consider integrating with:
  - Sentry for error tracking
  - Datadog for APM
  - New Relic for performance monitoring

## 🧪 Testing Deployment

After deployment, test with:

```bash
# Health check
curl https://your-app.vercel.app/health

# Test GEO analysis
curl -X POST https://your-app.vercel.app/api/geo/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "content": "Test content",
    "location": {"city": "Philadelphia", "state": "PA"}
  }'
```

## 🐛 Troubleshooting

### Common Issues

1. **Import Errors**: Ensure all dependencies are in `requirements.txt`
2. **Timeout**: Increase function timeout in Vercel settings
3. **Memory**: Increase memory allocation if needed
4. **Database**: Use external database for persistent storage

### Vercel-Specific

- **Function Size**: Keep functions under 50MB
- **Timeout**: Default is 10s, can increase to 60s on Pro plan
- **Cold Starts**: First request may be slower

## 📚 Additional Resources

- [Vercel Python Documentation](https://vercel.com/docs/concepts/functions/serverless-functions/runtimes/python)
- [Serverless Framework Docs](https://www.serverless.com/framework/docs)
- [Docker Documentation](https://docs.docker.com/)

## ✅ Deployment Checklist

- [ ] All dependencies in `requirements.txt`
- [ ] Environment variables configured
- [ ] API keys secured
- [ ] CORS configured
- [ ] Health check endpoint working
- [ ] Database configured (if using persistent storage)
- [ ] Monitoring set up
- [ ] Error handling in place
- [ ] Rate limiting configured (optional)
- [ ] Documentation updated with deployment URL

