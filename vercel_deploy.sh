#!/bin/bash
# Quick deployment script for Vercel

echo "🚀 Deploying to Vercel..."

# Check if Vercel CLI is installed
if ! command -v vercel &> /dev/null; then
    echo "❌ Vercel CLI not found. Installing..."
    npm install -g vercel
fi

# Check if logged in
if ! vercel whoami &> /dev/null; then
    echo "📝 Please login to Vercel..."
    vercel login
fi

# Set environment variables if not set
if [ -z "$OPENAI_API_KEY" ]; then
    echo "⚠️  OPENAI_API_KEY not set. Setting from .env..."
    if [ -f .env ]; then
        export OPENAI_API_KEY=$(grep OPENAI_API_KEY .env | cut -d '=' -f2)
    else
        echo "❌ No .env file found. Please set OPENAI_API_KEY environment variable."
        exit 1
    fi
fi

# Add environment variable to Vercel
echo "🔑 Setting OPENAI_API_KEY in Vercel..."
vercel env add OPENAI_API_KEY production <<< "$OPENAI_API_KEY" || echo "Environment variable may already exist"

# Deploy
echo "📦 Deploying..."
vercel --prod

echo "✅ Deployment complete!"
echo "🌐 Your API is now live at: https://your-project.vercel.app"

