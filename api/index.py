"""
Vercel Serverless Function Entry Point

This file is the entry point for Vercel serverless functions.
Place this in the api/ directory for Vercel deployment.
"""

from vercel_serverless import app

# Export the Flask app for Vercel
# Vercel will automatically detect and use this
__all__ = ['app']

