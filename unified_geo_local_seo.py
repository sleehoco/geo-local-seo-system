"""
Unified GEO + Local SEO System with Monitoring and Tracking

This module orchestrates both GEO optimization and Local SEO operations
with integrated monitoring, tracking, and reporting capabilities.
"""

import hashlib
from typing import Dict, List, Optional, Any, Tuple
from datetime import datetime, timedelta
from dataclasses import dataclass, asdict
import json

from geo_optimizer import GEOOptimizer, GEOAnalysis, GEOOptimizationConfig
from local_seo import (
    LocalSERPChecker, Location, LocalSERPResult,
    UULEGenerator, LocalSEOAnalyzer
)
from monitoring import (
    MonitoringDatabase, GEOTrackingRecord, LocalSEOTrackingRecord,
    BrandVisibilityRecord, MonitoringScheduler
)


@dataclass
class UnifiedAnalysisResult:
    """Combined GEO and Local SEO analysis result"""
    content_id: str
    timestamp: datetime
    
    # GEO Analysis
    geo_analysis: Optional[GEOAnalysis] = None
    geo_scores: Optional[Dict[str, float]] = None
    
    # Local SEO Analysis
    local_seo_results: Optional[List[LocalSERPResult]] = None
    ranking_data: Optional[Dict[str, Any]] = None
    
    # Combined Insights
    recommendations: List[str] = None
    priority_actions: List[str] = None
    
    def __post_init__(self):
        if self.recommendations is None:
            self.recommendations = []
        if self.priority_actions is None:
            self.priority_actions = []


@dataclass
class ContentLocationStrategy:
    """Strategy for optimizing content for specific locations"""
    content_id: str
    target_locations: List[Location]
    target_keywords: List[str]
    optimization_priority: str = "balanced"  # 'geo', 'local_seo', 'balanced'
    monitoring_enabled: bool = True
    monitoring_frequency: str = "daily"


class UnifiedGEOLocalSEO:
    """
    Unified system for GEO optimization and Local SEO with monitoring
    """
    
    def __init__(
        self,
        geo_config: Optional[GEOOptimizationConfig] = None,
        db_path: Optional[str] = None,
        openai_api_key: Optional[str] = None
    ):
        """
        Initialize unified GEO + Local SEO system
        
        Args:
            geo_config: Configuration for GEO optimizer
            db_path: Path to monitoring database (defaults to "geo_local_seo_monitoring.db" or /tmp/ for serverless)
            openai_api_key: OpenAI API key (optional, uses env var if not provided)
        """
        # Set default db_path for serverless environments
        if db_path is None:
            import os
            if os.getenv("VERCEL") or os.getenv("LAMBDA_TASK_ROOT"):
                # Serverless environment - use /tmp/
                db_path = os.getenv("DATABASE_PATH", "/tmp/geo_local_seo_monitoring.db")
            else:
                # Local environment
                db_path = "geo_local_seo_monitoring.db"
        
        # Initialize components
        self.geo_optimizer = GEOOptimizer(api_key=openai_api_key, config=geo_config)
        self.serp_checker = LocalSERPChecker()
        self.local_seo_analyzer = LocalSEOAnalyzer(self.serp_checker)
        self.database = MonitoringDatabase(db_path)
        self.scheduler = MonitoringScheduler(self.database)
        
        # Content tracking
        self.content_strategies: Dict[str, ContentLocationStrategy] = {}
    
    def analyze_content_for_location(
        self,
        content: str,
        location: Location,
        keywords: Optional[List[str]] = None,
        context: Optional[str] = None
    ) -> UnifiedAnalysisResult:
        """
        Perform comprehensive analysis combining GEO and Local SEO
        
        Args:
            content: Content to analyze
            location: Target location for Local SEO
            keywords: Keywords to check (if None, extracts from content)
            context: Additional context for GEO analysis
            
        Returns:
            UnifiedAnalysisResult with combined insights
        """
        content_id = self._generate_content_id(content)
        timestamp = datetime.now()
        
        # Perform GEO analysis
        geo_analysis = self.geo_optimizer.analyze_content(content, context)
        
        # Save GEO tracking
        geo_record = GEOTrackingRecord(
            content_id=content_id,
            content_score=geo_analysis.content_score,
            clarity_score=geo_analysis.clarity_score,
            structure_score=geo_analysis.structure_score,
            comprehensiveness_score=geo_analysis.comprehensiveness_score,
            suggestions_count=len(geo_analysis.suggestions),
            data={
                "suggestions": geo_analysis.suggestions,
                "optimized_content": geo_analysis.optimized_content,
                "metadata": geo_analysis.metadata or {}
            }
        )
        self.database.save_geo_analysis(geo_record, content_id)
        
        # Perform Local SEO checks
        local_seo_results = []
        ranking_data = {}
        
        if keywords:
            for keyword in keywords:
                try:
                    serp_result = self.serp_checker.check_local_serp(keyword, location)
                    local_seo_results.append(serp_result)
                    
                    # Save ranking tracking
                    ranking_record = LocalSEOTrackingRecord(
                        keyword=keyword,
                        location=f"{location.city}, {location.state}" if location.city else location.zip_code or "",
                        uule_code=serp_result.uule_code,
                        total_results=serp_result.total_results,
                        data={
                            "search_url": serp_result.search_url,
                            "organic_results": [
                                {"position": r.position, "title": r.title, "url": r.url}
                                for r in serp_result.organic_results[:10]
                            ],
                            "local_pack_results": [
                                {"position": r.position, "title": r.business_name, "address": r.address}
                                for r in serp_result.local_pack_results
                            ]
                        }
                    )
                    self.database.save_local_seo_ranking(ranking_record)
                    
                    ranking_data[keyword] = {
                        "organic_count": len(serp_result.organic_results),
                        "local_pack_count": len(serp_result.local_pack_results),
                        "top_3": [
                            {"position": r.position, "title": r.title}
                            for r in serp_result.organic_results[:3]
                        ]
                    }
                except Exception as e:
                    print(f"Error checking keyword '{keyword}': {e}")
        
        # Generate combined recommendations
        recommendations = self._generate_recommendations(geo_analysis, ranking_data)
        priority_actions = self._prioritize_actions(geo_analysis, ranking_data)
        
        return UnifiedAnalysisResult(
            content_id=content_id,
            timestamp=timestamp,
            geo_analysis=geo_analysis,
            geo_scores={
                "content": geo_analysis.content_score,
                "clarity": geo_analysis.clarity_score,
                "structure": geo_analysis.structure_score,
                "comprehensiveness": geo_analysis.comprehensiveness_score
            },
            local_seo_results=local_seo_results,
            ranking_data=ranking_data,
            recommendations=recommendations,
            priority_actions=priority_actions
        )
    
    def optimize_content_for_location(
        self,
        content: str,
        location: Location,
        keywords: Optional[List[str]] = None,
        context: Optional[str] = None,
        focus_areas: Optional[List[str]] = None
    ) -> Tuple[str, UnifiedAnalysisResult]:
        """
        Optimize content for both GEO and Local SEO
        
        Returns:
            Tuple of (optimized_content, analysis_result)
        """
        # Perform analysis first
        analysis = self.analyze_content_for_location(content, location, keywords, context)
        
        # Optimize content with GEO
        optimized = self.geo_optimizer.optimize_content(
            content,
            context=context,
            focus_areas=focus_areas
        )
        
        # Add local SEO optimizations
        if keywords:
            optimized = self._enhance_for_local_seo(optimized, keywords, location)
        
        # Update analysis with optimized content
        analysis.geo_analysis.optimized_content = optimized
        
        return optimized, analysis
    
    def track_ranking(
        self,
        keyword: str,
        location: Location,
        target_url: str
    ) -> Dict[str, Any]:
        """
        Track ranking for a specific keyword and location
        
        Returns:
            Ranking analysis dictionary
        """
        analysis = self.local_seo_analyzer.analyze_ranking(keyword, target_url, location)
        
        # Save to database
        record = LocalSEOTrackingRecord(
            keyword=keyword,
            location=f"{location.city}, {location.state}" if location.city else location.zip_code or "",
            uule_code=UULEGenerator.generate_uule(location),
            target_url=target_url,
            organic_rank=analysis.get("organic_rank"),
            local_pack_rank=analysis.get("local_pack_rank"),
            total_results=analysis.get("total_organic_results", 0),
            data={"search_url": "", "analysis": analysis}
        )
        self.database.save_local_seo_ranking(record)
        
        return analysis
    
    def monitor_content_strategy(
        self,
        strategy: ContentLocationStrategy
    ):
        """
        Set up monitoring for a content location strategy
        
        Args:
            strategy: Content location strategy configuration
        """
        self.content_strategies[strategy.content_id] = strategy
        
        if strategy.monitoring_enabled:
            # Schedule regular monitoring
            # This would integrate with a task scheduler
            print(f"Monitoring enabled for content: {strategy.content_id}")
            print(f"  Locations: {len(strategy.target_locations)}")
            print(f"  Keywords: {len(strategy.target_keywords)}")
            print(f"  Frequency: {strategy.monitoring_frequency}")
    
    def get_performance_report(
        self,
        content_id: Optional[str] = None,
        days: int = 30
    ) -> Dict[str, Any]:
        """
        Generate comprehensive performance report
        
        Args:
            content_id: Specific content to report on (None for overall)
            days: Number of days to include
            
        Returns:
            Performance report dictionary
        """
        report = {
            "period_days": days,
            "generated_at": datetime.now().isoformat(),
            "summary": self.database.get_performance_summary(days),
        }
        
        if content_id:
            # Content-specific report
            geo_history = self.database.get_geo_history(content_id, days)
            report["content_id"] = content_id
            report["geo_history"] = geo_history
            
            if content_id in self.content_strategies:
                strategy = self.content_strategies[content_id]
                report["strategy"] = {
                    "locations": len(strategy.target_locations),
                    "keywords": len(strategy.target_keywords),
                    "optimization_priority": strategy.optimization_priority
                }
                
                # Get ranking history for strategy keywords
                ranking_history = {}
                for keyword in strategy.target_keywords:
                    for location in strategy.target_locations:
                        loc_str = f"{location.city}, {location.state}" if location.city else location.zip_code or ""
                        history = self.database.get_ranking_history(keyword, loc_str, days)
                        if history:
                            ranking_history[f"{keyword}_{loc_str}"] = history
                report["ranking_history"] = ranking_history
        else:
            # Overall report
            report["overall"] = True
        
        return report
    
    def get_ranking_trends(
        self,
        keyword: str,
        location: Location,
        days: int = 30
    ) -> Dict[str, Any]:
        """Get ranking trends for a keyword and location"""
        loc_str = f"{location.city}, {location.state}" if location.city else location.zip_code or ""
        df = self.database.get_ranking_trend(keyword, loc_str, days)
        
        if df.empty:
            return {"keyword": keyword, "location": loc_str, "trend": "No data"}
        
        trend = {
            "keyword": keyword,
            "location": loc_str,
            "data_points": len(df),
            "current_rank": df.iloc[-1]['organic_rank'] if 'organic_rank' in df.columns else None,
            "best_rank": df['organic_rank'].min() if 'organic_rank' in df.columns else None,
            "worst_rank": df['organic_rank'].max() if 'organic_rank' in df.columns else None,
            "average_rank": df['organic_rank'].mean() if 'organic_rank' in df.columns else None,
            "trend_direction": "improving" if len(df) > 1 and df.iloc[-1]['organic_rank'] < df.iloc[0]['organic_rank'] else "declining"
        }
        
        return trend
    
    def _generate_content_id(self, content: str) -> str:
        """Generate unique content ID"""
        return hashlib.md5(content.encode()).hexdigest()[:16]
    
    def _enhance_for_local_seo(
        self,
        content: str,
        keywords: List[str],
        location: Location
    ) -> str:
        """Enhance content for local SEO"""
        # Add location context naturally
        location_text = ""
        if location.city and location.state:
            location_text = f" in {location.city}, {location.state}"
        elif location.zip_code:
            location_text = f" in {location.zip_code}"
        
        # Simple enhancement - in production, use LLM for better integration
        enhanced = content
        if location_text and location_text not in content:
            # Add location context to first paragraph if not present
            sentences = content.split('.')
            if len(sentences) > 0:
                first_sentence = sentences[0].strip()
                if location.city and location.city.lower() not in first_sentence.lower():
                    sentences[0] = first_sentence + location_text + "."
                    enhanced = '. '.join(sentences)
        
        return enhanced
    
    def _generate_recommendations(
        self,
        geo_analysis: GEOAnalysis,
        ranking_data: Dict[str, Any]
    ) -> List[str]:
        """Generate combined recommendations"""
        recommendations = []
        
        # GEO-based recommendations
        if geo_analysis.content_score < 0.7:
            recommendations.append("Content needs significant GEO optimization")
        
        if geo_analysis.clarity_score < 0.7:
            recommendations.append("Improve content clarity for better AI understanding")
        
        if geo_analysis.structure_score < 0.7:
            recommendations.append("Restructure content with clear headings and sections")
        
        # Local SEO recommendations
        if ranking_data:
            for keyword, data in ranking_data.items():
                if data.get("local_pack_count", 0) == 0:
                    recommendations.append(f"Consider optimizing for local pack for '{keyword}'")
        
        return recommendations
    
    def _prioritize_actions(
        self,
        geo_analysis: GEOAnalysis,
        ranking_data: Dict[str, Any]
    ) -> List[str]:
        """Prioritize actions based on analysis"""
        actions = []
        
        # High priority: Low scores
        if geo_analysis.content_score < 0.6:
            actions.append("URGENT: Optimize content for GEO (score < 0.6)")
        
        if geo_analysis.clarity_score < 0.6:
            actions.append("HIGH: Improve content clarity")
        
        # Medium priority: Missing local pack
        if ranking_data:
            missing_local = [k for k, v in ranking_data.items() if v.get("local_pack_count", 0) == 0]
            if missing_local:
                actions.append(f"MEDIUM: Optimize for local pack: {', '.join(missing_local[:3])}")
        
        return actions
    
    def close(self):
        """Close database connections"""
        self.database.close()


def main():
    """Example usage"""
    print("Unified GEO + Local SEO System\n")
    
    # Initialize system
    system = UnifiedGEOLocalSEO()
    
    # Example content
    content = """
    Python is a programming language. It's used for many things.
    You can write code with it. It's popular.
    """
    
    # Example location
    location = Location(
        zip_code="19119",
        city="Philadelphia",
        state="Pennsylvania",
        country="United States"
    )
    
    # Analyze content for location
    print("Analyzing content for location...")
    result = system.analyze_content_for_location(
        content,
        location,
        keywords=["python programming", "coding classes"]
    )
    
    print(f"\nContent ID: {result.content_id}")
    print(f"GEO Scores:")
    for key, value in result.geo_scores.items():
        print(f"  {key}: {value:.2f}")
    
    print(f"\nRecommendations:")
    for rec in result.recommendations:
        print(f"  - {rec}")
    
    print(f"\nPriority Actions:")
    for action in result.priority_actions:
        print(f"  - {action}")
    
    # Get performance report
    print("\n" + "="*60)
    print("Performance Report")
    print("="*60)
    report = system.get_performance_report(days=7)
    print(json.dumps(report, indent=2, default=str))
    
    system.close()


if __name__ == "__main__":
    main()

