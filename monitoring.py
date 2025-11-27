"""
Monitoring and Tracking System for GEO and Local SEO

This module provides tracking, historical data storage, and monitoring
capabilities for both GEO optimization and Local SEO performance.
"""

import json
import sqlite3
from typing import Dict, List, Optional, Any
from datetime import datetime, timedelta
from dataclasses import dataclass, asdict
from pathlib import Path
import pandas as pd


@dataclass
class TrackingRecord:
    """Base tracking record"""
    id: Optional[int] = None
    timestamp: datetime = None
    record_type: str = ""  # 'geo_analysis', 'local_serp', 'ranking', etc.
    data: Dict[str, Any] = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()
        if self.data is None:
            self.data = {}


@dataclass
class GEOTrackingRecord(TrackingRecord):
    """GEO analysis tracking record"""
    content_id: str = ""
    content_score: float = 0.0
    clarity_score: float = 0.0
    structure_score: float = 0.0
    comprehensiveness_score: float = 0.0
    suggestions_count: int = 0
    
    def __post_init__(self):
        super().__post_init__()
        self.record_type = "geo_analysis"


@dataclass
class LocalSEOTrackingRecord(TrackingRecord):
    """Local SEO tracking record"""
    keyword: str = ""
    location: str = ""
    uule_code: str = ""
    organic_rank: Optional[int] = None
    local_pack_rank: Optional[int] = None
    target_url: Optional[str] = None
    total_results: int = 0
    
    def __post_init__(self):
        super().__post_init__()
        self.record_type = "local_serp"


@dataclass
class BrandVisibilityRecord(TrackingRecord):
    """Brand visibility tracking in AI engines"""
    brand_name: str = ""
    engine: str = ""  # 'chatgpt', 'perplexity', 'gemini', etc.
    visibility_score: float = 0.0
    mentions_count: int = 0
    citations: List[str] = None
    
    def __post_init__(self):
        super().__post_init__()
        self.record_type = "brand_visibility"
        if self.citations is None:
            self.citations = []


class MonitoringDatabase:
    """Database for storing tracking and monitoring data"""
    
    def __init__(self, db_path: str = "geo_local_seo_monitoring.db"):
        """
        Initialize monitoring database
        
        Args:
            db_path: Path to SQLite database file
        """
        self.db_path = db_path
        self.conn = None
        self._initialize_database()
    
    def _initialize_database(self):
        """Create database tables if they don't exist"""
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row
        
        cursor = self.conn.cursor()
        
        # Main tracking table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tracking_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                record_type TEXT NOT NULL,
                data TEXT NOT NULL,
                content_id TEXT,
                keyword TEXT,
                location TEXT,
                brand_name TEXT,
                engine TEXT,
                score REAL,
                rank INTEGER
            )
        """)
        
        # GEO analysis table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS geo_analyses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                content_id TEXT NOT NULL,
                content_score REAL,
                clarity_score REAL,
                structure_score REAL,
                comprehensiveness_score REAL,
                suggestions_count INTEGER,
                suggestions TEXT,
                optimized_content TEXT,
                metadata TEXT
            )
        """)
        
        # Local SEO rankings table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS local_seo_rankings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                keyword TEXT NOT NULL,
                location TEXT NOT NULL,
                uule_code TEXT,
                target_url TEXT,
                organic_rank INTEGER,
                local_pack_rank INTEGER,
                total_results INTEGER,
                search_url TEXT,
                results_data TEXT
            )
        """)
        
        # Brand visibility table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS brand_visibility (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                brand_name TEXT NOT NULL,
                engine TEXT NOT NULL,
                visibility_score REAL,
                mentions_count INTEGER,
                citations TEXT,
                metadata TEXT
            )
        """)
        
        # Create indexes
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_tracking_timestamp 
            ON tracking_records(timestamp)
        """)
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_tracking_type 
            ON tracking_records(record_type)
        """)
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_geo_content_id 
            ON geo_analyses(content_id)
        """)
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_local_keyword_location 
            ON local_seo_rankings(keyword, location)
        """)
        
        self.conn.commit()
    
    def save_geo_analysis(self, record: GEOTrackingRecord, content_hash: Optional[str] = None):
        """Save GEO analysis record"""
        cursor = self.conn.cursor()
        content_id = content_hash or record.content_id or str(hash(str(record.data)))
        
        cursor.execute("""
            INSERT INTO geo_analyses 
            (timestamp, content_id, content_score, clarity_score, structure_score,
             comprehensiveness_score, suggestions_count, suggestions, optimized_content, metadata)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            record.timestamp.isoformat(),
            content_id,
            record.content_score,
            record.clarity_score,
            record.structure_score,
            record.comprehensiveness_score,
            record.suggestions_count,
            json.dumps(record.data.get('suggestions', [])),
            record.data.get('optimized_content'),
            json.dumps(record.data.get('metadata', {}))
        ))
        self.conn.commit()
        return cursor.lastrowid
    
    def save_local_seo_ranking(self, record: LocalSEOTrackingRecord):
        """Save Local SEO ranking record"""
        cursor = self.conn.cursor()
        
        cursor.execute("""
            INSERT INTO local_seo_rankings
            (timestamp, keyword, location, uule_code, target_url, organic_rank,
             local_pack_rank, total_results, search_url, results_data)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            record.timestamp.isoformat(),
            record.keyword,
            record.location,
            record.uule_code,
            record.target_url,
            record.organic_rank,
            record.local_pack_rank,
            record.total_results,
            record.data.get('search_url', ''),
            json.dumps(record.data)
        ))
        self.conn.commit()
        return cursor.lastrowid
    
    def save_brand_visibility(self, record: BrandVisibilityRecord):
        """Save brand visibility record"""
        cursor = self.conn.cursor()
        
        cursor.execute("""
            INSERT INTO brand_visibility
            (timestamp, brand_name, engine, visibility_score, mentions_count, citations, metadata)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            record.timestamp.isoformat(),
            record.brand_name,
            record.engine,
            record.visibility_score,
            record.mentions_count,
            json.dumps(record.citations),
            json.dumps(record.data.get('metadata', {}))
        ))
        self.conn.commit()
        return cursor.lastrowid
    
    def get_geo_history(
        self,
        content_id: Optional[str] = None,
        days: int = 30
    ) -> List[Dict]:
        """Get GEO analysis history"""
        cursor = self.conn.cursor()
        cutoff_date = (datetime.now() - timedelta(days=days)).isoformat()
        
        if content_id:
            cursor.execute("""
                SELECT * FROM geo_analyses
                WHERE content_id = ? AND timestamp >= ?
                ORDER BY timestamp DESC
            """, (content_id, cutoff_date))
        else:
            cursor.execute("""
                SELECT * FROM geo_analyses
                WHERE timestamp >= ?
                ORDER BY timestamp DESC
            """, (cutoff_date,))
        
        rows = cursor.fetchall()
        return [dict(row) for row in rows]
    
    def get_ranking_history(
        self,
        keyword: Optional[str] = None,
        location: Optional[str] = None,
        days: int = 30
    ) -> List[Dict]:
        """Get Local SEO ranking history"""
        cursor = self.conn.cursor()
        cutoff_date = (datetime.now() - timedelta(days=days)).isoformat()
        
        query = "SELECT * FROM local_seo_rankings WHERE timestamp >= ?"
        params = [cutoff_date]
        
        if keyword:
            query += " AND keyword = ?"
            params.append(keyword)
        
        if location:
            query += " AND location = ?"
            params.append(location)
        
        query += " ORDER BY timestamp DESC"
        
        cursor.execute(query, params)
        rows = cursor.fetchall()
        return [dict(row) for row in rows]
    
    def get_ranking_trend(
        self,
        keyword: str,
        location: str,
        days: int = 30
    ) -> pd.DataFrame:
        """Get ranking trend as DataFrame"""
        history = self.get_ranking_history(keyword, location, days)
        
        if not history:
            return pd.DataFrame()
        
        df = pd.DataFrame(history)
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        df = df.sort_values('timestamp')
        
        return df
    
    def get_brand_visibility_history(
        self,
        brand_name: str,
        engine: Optional[str] = None,
        days: int = 30
    ) -> List[Dict]:
        """Get brand visibility history"""
        cursor = self.conn.cursor()
        cutoff_date = (datetime.now() - timedelta(days=days)).isoformat()
        
        if engine:
            cursor.execute("""
                SELECT * FROM brand_visibility
                WHERE brand_name = ? AND engine = ? AND timestamp >= ?
                ORDER BY timestamp DESC
            """, (brand_name, engine, cutoff_date))
        else:
            cursor.execute("""
                SELECT * FROM brand_visibility
                WHERE brand_name = ? AND timestamp >= ?
                ORDER BY timestamp DESC
            """, (brand_name, cutoff_date))
        
        rows = cursor.fetchall()
        return [dict(row) for row in rows]
    
    def get_performance_summary(
        self,
        days: int = 30
    ) -> Dict[str, Any]:
        """Get overall performance summary"""
        cursor = self.conn.cursor()
        cutoff_date = (datetime.now() - timedelta(days=days)).isoformat()
        
        summary = {}
        
        # GEO statistics
        cursor.execute("""
            SELECT 
                COUNT(*) as total_analyses,
                AVG(content_score) as avg_content_score,
                AVG(clarity_score) as avg_clarity_score,
                AVG(structure_score) as avg_structure_score,
                AVG(comprehensiveness_score) as avg_comprehensiveness_score
            FROM geo_analyses
            WHERE timestamp >= ?
        """, (cutoff_date,))
        geo_stats = cursor.fetchone()
        summary['geo'] = dict(geo_stats) if geo_stats else {}
        
        # Local SEO statistics
        cursor.execute("""
            SELECT 
                COUNT(*) as total_checks,
                COUNT(DISTINCT keyword) as unique_keywords,
                COUNT(DISTINCT location) as unique_locations,
                AVG(CASE WHEN organic_rank IS NOT NULL THEN organic_rank ELSE NULL END) as avg_organic_rank
            FROM local_seo_rankings
            WHERE timestamp >= ?
        """, (cutoff_date,))
        local_stats = cursor.fetchone()
        summary['local_seo'] = dict(local_stats) if local_stats else {}
        
        # Brand visibility statistics
        cursor.execute("""
            SELECT 
                COUNT(*) as total_checks,
                COUNT(DISTINCT brand_name) as unique_brands,
                COUNT(DISTINCT engine) as unique_engines,
                AVG(visibility_score) as avg_visibility_score
            FROM brand_visibility
            WHERE timestamp >= ?
        """, (cutoff_date,))
        brand_stats = cursor.fetchone()
        summary['brand_visibility'] = dict(brand_stats) if brand_stats else {}
        
        return summary
    
    def close(self):
        """Close database connection"""
        if self.conn:
            self.conn.close()


class MonitoringScheduler:
    """Schedules and manages monitoring tasks"""
    
    def __init__(self, database: MonitoringDatabase):
        self.database = database
        self.tasks = []
    
    def schedule_geo_analysis(
        self,
        content: str,
        content_id: str,
        frequency: str = "daily",
        geo_optimizer: Any = None
    ):
        """Schedule regular GEO analysis"""
        # This would integrate with a scheduler like APScheduler
        # For now, just store the task configuration
        task = {
            "type": "geo_analysis",
            "content": content,
            "content_id": content_id,
            "frequency": frequency,
            "optimizer": geo_optimizer
        }
        self.tasks.append(task)
        return task
    
    def schedule_ranking_check(
        self,
        keyword: str,
        location: str,
        target_url: str,
        frequency: str = "daily",
        serp_checker: Any = None
    ):
        """Schedule regular ranking checks"""
        task = {
            "type": "ranking_check",
            "keyword": keyword,
            "location": location,
            "target_url": target_url,
            "frequency": frequency,
            "checker": serp_checker
        }
        self.tasks.append(task)
        return task


def main():
    """Example usage"""
    print("Monitoring System - Example Usage\n")
    
    # Initialize database
    db = MonitoringDatabase("test_monitoring.db")
    
    # Save GEO analysis
    geo_record = GEOTrackingRecord(
        content_id="test_content_1",
        content_score=0.85,
        clarity_score=0.90,
        structure_score=0.80,
        comprehensiveness_score=0.85,
        suggestions_count=5,
        data={
            "suggestions": ["Add more context", "Improve structure"],
            "optimized_content": "Optimized version..."
        }
    )
    db.save_geo_analysis(geo_record)
    print("Saved GEO analysis record")
    
    # Save Local SEO ranking
    local_record = LocalSEOTrackingRecord(
        keyword="restaurants near me",
        location="Philadelphia, PA",
        uule_code="w+CAIQICIgMTkxMTk=",
        organic_rank=3,
        local_pack_rank=1,
        total_results=10,
        data={"search_url": "https://..."}
    )
    db.save_local_seo_ranking(local_record)
    print("Saved Local SEO ranking record")
    
    # Get history
    history = db.get_geo_history(days=7)
    print(f"\nGEO history (last 7 days): {len(history)} records")
    
    # Get summary
    summary = db.get_performance_summary(days=7)
    print(f"\nPerformance Summary:")
    print(json.dumps(summary, indent=2, default=str))
    
    db.close()


if __name__ == "__main__":
    main()

