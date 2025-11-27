# Quick Deploy to Vercel

## 🚀 Fastest Way to Deploy

### Step 1: Install Vercel CLI
```bash
npm install -g vercel
```

### Step 2: Login
```bash
vercel login
```

### Step 3: Set API Key
```bash
vercel env add OPENAI_API_KEY
# Paste your OpenAI API key when prompted
```

### Step 4: Deploy
```bash
vercel --prod
```

That's it! Your API will be live in seconds.

## 📋 Alternative: GitHub Integration

1. **Push to GitHub:**
   ```bash
   git init
   git add .
   git commit -m "Deploy to Vercel"
   git remote add origin <your-repo-url>
   git push -u origin main
   ```

2. **Import to Vercel:**
   - Go to [vercel.com/new](https://vercel.com/new)
   - Import your repository
   - Add `OPENAI_API_KEY` environment variable
   - Deploy!

## 🔗 Your API Endpoints

After deployment, use:
- `https://your-project.vercel.app/health` - Health check
- `https://your-project.vercel.app/api/geo/analyze` - Analyze content
- `https://your-project.vercel.app/api/local-seo/track` - Track rankings

## 📝 Full Documentation

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed deployment guides for:
- Vercel
- AWS Lambda
- Google Cloud Run
- Heroku
- Railway
- Render
- Docker

