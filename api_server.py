"""
REST API Server for Unified GEO + Local SEO System

Provides HTTP API endpoints for GEO optimization, Local SEO tracking,
and monitoring capabilities.
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from datetime import datetime
from typing import Dict, Any

from unified_geo_local_seo import UnifiedGEOLocalSEO, Location, ContentLocationStrategy
from geo_optimizer import GEOOptimizationConfig
from reporting import ReportGenerator


app = Flask(__name__)
CORS(app)  # Enable CORS for frontend integration

# Global system instance
system = None


def get_system() -> UnifiedGEOLocalSEO:
    """Get or create system instance"""
    global system
    if system is None:
        system = UnifiedGEOLocalSEO()
    return system


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({"status": "healthy", "timestamp": datetime.now().isoformat()})


@app.route('/api/geo/analyze', methods=['POST'])
def analyze_content():
    """Analyze content for GEO optimization"""
    try:
        data = request.json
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


@app.route('/api/geo/optimize', methods=['POST'])
def optimize_content():
    """Optimize content for GEO and Local SEO"""
    try:
        data = request.json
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


@app.route('/api/local-seo/track', methods=['POST'])
def track_ranking():
    """Track ranking for keyword and location"""
    try:
        data = request.json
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


@app.route('/api/local-seo/check', methods=['POST'])
def check_serp():
    """Check local SERP for keyword and location"""
    try:
        data = request.json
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


@app.route('/api/monitor/setup', methods=['POST'])
def setup_monitoring():
    """Set up monitoring for content strategy"""
    try:
        data = request.json
        content = data.get('content')
        locations_data = data.get('locations', [])
        keywords = data.get('keywords', [])
        
        if not content or not locations_data:
            return jsonify({"error": "Content and locations are required"}), 400
        
        locations = []
        for loc_data in locations_data:
            locations.append(Location(
                zip_code=loc_data.get('zip_code'),
                city=loc_data.get('city'),
                state=loc_data.get('state'),
                country=loc_data.get('country', 'United States')
            ))
        
        import hashlib
        content_id = hashlib.md5(content.encode()).hexdigest()[:16]
        
        strategy = ContentLocationStrategy(
            content_id=content_id,
            target_locations=locations,
            target_keywords=keywords,
            optimization_priority=data.get('priority', 'balanced'),
            monitoring_enabled=True,
            monitoring_frequency=data.get('frequency', 'daily')
        )
        
        sys = get_system()
        sys.monitor_content_strategy(strategy)
        
        return jsonify({
            "content_id": content_id,
            "status": "monitoring_enabled",
            "locations_count": len(locations),
            "keywords_count": len(keywords)
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/api/uule/generate', methods=['POST'])
def generate_uule():
    """Generate UULE code for location"""
    try:
        data = request.json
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


@app.teardown_appcontext
def close_db(error):
    """Close database connection on app teardown"""
    global system
    if system:
        system.close()


if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('DEBUG', 'False').lower() == 'true'
    
    print(f"Starting GEO + Local SEO API server on port {port}")
    print(f"API Documentation:")
    print(f"  GET  /health - Health check")
    print(f"  POST /api/geo/analyze - Analyze content")
    print(f"  POST /api/geo/optimize - Optimize content")
    print(f"  POST /api/local-seo/track - Track ranking")
    print(f"  POST /api/local-seo/check - Check SERP")
    print(f"  GET  /api/reports/performance - Get performance report")
    print(f"  GET  /api/reports/trends - Get ranking trends")
    print(f"  POST /api/monitor/setup - Set up monitoring")
    print(f"  POST /api/uule/generate - Generate UULE code")
    
    app.run(host='0.0.0.0', port=port, debug=debug)

