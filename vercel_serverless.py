"""
Serverless-compatible API Server for Vercel Deployment

This is a serverless-optimized version of the API server
that works with Vercel's serverless functions.
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import sys
from datetime import datetime
from typing import Dict, Any

# Add current directory to path for imports
sys.path.insert(0, os.path.dirname(__file__))

try:
    from unified_geo_local_seo import UnifiedGEOLocalSEO, Location, ContentLocationStrategy
    from geo_optimizer import GEOOptimizationConfig
    from reporting import ReportGenerator
except ImportError as e:
    print(f"Import error: {e}")
    # For serverless, we'll handle imports gracefully

app = Flask(__name__)
CORS(app)

# Use environment variable for database path in serverless
DB_PATH = os.getenv("DATABASE_PATH", "/tmp/geo_local_seo_monitoring.db")

# Global system instance (lazy initialization)
_system = None

def get_system() -> UnifiedGEOLocalSEO:
    """Get or create system instance (lazy loading for serverless)"""
    global _system
    if _system is None:
        try:
            _system = UnifiedGEOLocalSEO(db_path=DB_PATH)
        except Exception as e:
            print(f"Error initializing system: {e}")
            raise
    return _system

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "platform": "vercel",
        "version": "2.0"
    })

@app.route('/api/geo/analyze', methods=['POST', 'OPTIONS'])
def analyze_content():
    """Analyze content for GEO optimization"""
    if request.method == 'OPTIONS':
        return jsonify({}), 200
    
    try:
        data = request.json or {}
        content = data.get('content')
        if not content:
            return jsonify({"error": "Content is required"}), 400
        
        location_data = data.get('location', {})
        location = Location(
            address=location_data.get('address'),
            zip_code=location_data.get('zip_code'),
            city=location_data.get('city'),
            state=location_data.get('state'),
            country=location_data.get('country', 'United States')
        )
        
        keywords = data.get('keywords', [])
        context = data.get('context')
        
        sys = get_system()
        result = sys.analyze_content_for_location(
            content,
            location,
            keywords=keywords if keywords else None,
            context=context
        )
        
        return jsonify({
            "content_id": result.content_id,
            "timestamp": result.timestamp.isoformat(),
            "geo_scores": result.geo_scores,
            "ranking_data": result.ranking_data,
            "recommendations": result.recommendations,
            "priority_actions": result.priority_actions
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/geo/optimize', methods=['POST', 'OPTIONS'])
def optimize_content():
    """Optimize content for GEO and Local SEO"""
    if request.method == 'OPTIONS':
        return jsonify({}), 200
    
    try:
        data = request.json or {}
        content = data.get('content')
        if not content:
            return jsonify({"error": "Content is required"}), 400
        
        location_data = data.get('location', {})
        location = Location(
            address=location_data.get('address'),
            zip_code=location_data.get('zip_code'),
            city=location_data.get('city'),
            state=location_data.get('state'),
            country=location_data.get('country', 'United States')
        )
        
        keywords = data.get('keywords', [])
        context = data.get('context')
        focus_areas = data.get('focus_areas')
        
        sys = get_system()
        optimized, analysis = sys.optimize_content_for_location(
            content,
            location,
            keywords=keywords if keywords else None,
            context=context,
            focus_areas=focus_areas
        )
        
        return jsonify({
            "optimized_content": optimized,
            "content_id": analysis.content_id,
            "geo_scores": analysis.geo_scores,
            "recommendations": analysis.recommendations
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/local-seo/track', methods=['POST', 'OPTIONS'])
def track_ranking():
    """Track ranking for keyword and location"""
    if request.method == 'OPTIONS':
        return jsonify({}), 200
    
    try:
        data = request.json or {}
        keyword = data.get('keyword')
        target_url = data.get('url')
        
        if not keyword or not target_url:
            return jsonify({"error": "Keyword and URL are required"}), 400
        
        location_data = data.get('location', {})
        location = Location(
            address=location_data.get('address'),
            zip_code=location_data.get('zip_code'),
            city=location_data.get('city'),
            state=location_data.get('state'),
            country=location_data.get('country', 'United States')
        )
        
        sys = get_system()
        result = sys.track_ranking(keyword, location, target_url)
        
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/local-seo/check', methods=['POST', 'OPTIONS'])
def check_serp():
    """Check local SERP for keyword and location"""
    if request.method == 'OPTIONS':
        return jsonify({}), 200
    
    try:
        data = request.json or {}
        keyword = data.get('keyword')
        
        if not keyword:
            return jsonify({"error": "Keyword is required"}), 400
        
        location_data = data.get('location', {})
        location = Location(
            address=location_data.get('address'),
            zip_code=location_data.get('zip_code'),
            city=location_data.get('city'),
            state=location_data.get('state'),
            country=location_data.get('country', 'United States')
        )
        
        sys = get_system()
        result = sys.serp_checker.check_local_serp(keyword, location)
        
        return jsonify({
            "keyword": result.keyword,
            "location": f"{location.city}, {location.state}" if location.city else location.zip_code,
            "uule_code": result.uule_code,
            "search_url": result.search_url,
            "timestamp": result.timestamp.isoformat(),
            "total_results": result.total_results,
            "organic_results": [
                {
                    "position": r.position,
                    "title": r.title,
                    "url": r.url,
                    "snippet": r.snippet
                }
                for r in result.organic_results
            ],
            "local_pack_results": [
                {
                    "position": r.position,
                    "business_name": r.business_name,
                    "address": r.address,
                    "phone": r.phone,
                    "rating": r.rating,
                    "reviews_count": r.reviews_count
                }
                for r in result.local_pack_results
            ]
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/reports/performance', methods=['GET'])
def get_performance_report():
    """Get performance report"""
    try:
        content_id = request.args.get('content_id')
        days = int(request.args.get('days', 30))
        
        sys = get_system()
        report = sys.get_performance_report(content_id=content_id, days=days)
        
        return jsonify(report)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/reports/trends', methods=['GET'])
def get_trends():
    """Get ranking trends"""
    try:
        keyword = request.args.get('keyword')
        city = request.args.get('city')
        state = request.args.get('state')
        zip_code = request.args.get('zip_code')
        days = int(request.args.get('days', 30))
        
        if not keyword:
            return jsonify({"error": "Keyword is required"}), 400
        
        location = Location(
            zip_code=zip_code,
            city=city,
            state=state,
            country=request.args.get('country', 'United States')
        )
        
        sys = get_system()
        trend = sys.get_ranking_trends(keyword, location, days)
        
        return jsonify(trend)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/uule/generate', methods=['POST', 'OPTIONS'])
def generate_uule():
    """Generate UULE code for location"""
    if request.method == 'OPTIONS':
        return jsonify({}), 200
    
    try:
        data = request.json or {}
        location_data = data.get('location', {})
        
        location = Location(
            address=location_data.get('address'),
            zip_code=location_data.get('zip_code'),
            city=location_data.get('city'),
            state=location_data.get('state'),
            country=location_data.get('country', 'United States')
        )
        
        from local_seo import UULEGenerator
        uule, search_url = UULEGenerator.generate_search_url(
            data.get('keyword', 'test'),
            location
        )
        
        return jsonify({
            "uule_code": uule,
            "search_url": search_url,
            "location": f"{location.city}, {location.state}" if location.city else location.zip_code
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# Vercel serverless function handler
def handler(request):
    """Vercel serverless function handler"""
    return app(request.environ, lambda status, headers: None)

# For local testing
if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)

