"""
Reporting and Analytics Dashboard for GEO + Local SEO

This module provides reporting, analytics, and visualization capabilities
for monitoring GEO and Local SEO performance.
"""

import json
from typing import Dict, List, Optional, Any
from datetime import datetime, timedelta
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

from monitoring import MonitoringDatabase
from unified_geo_local_seo import UnifiedGEOLocalSEO


class ReportGenerator:
    """Generates comprehensive reports and analytics"""
    
    def __init__(self, system: UnifiedGEOLocalSEO):
        self.system = system
        self.database = system.database
    
    def generate_html_report(
        self,
        content_id: Optional[str] = None,
        days: int = 30,
        output_path: Optional[str] = None
    ) -> str:
        """
        Generate HTML performance report
        
        Args:
            content_id: Specific content ID or None for overall
            days: Number of days to include
            output_path: Path to save HTML file
            
        Returns:
            HTML report as string
        """
        report_data = self.system.get_performance_report(content_id, days)
        
        html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>GEO + Local SEO Performance Report</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            margin: 20px;
            background-color: #f5f5f5;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background-color: white;
            padding: 30px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        h1 {{
            color: #333;
            border-bottom: 3px solid #4CAF50;
            padding-bottom: 10px;
        }}
        h2 {{
            color: #555;
            margin-top: 30px;
            border-left: 4px solid #4CAF50;
            padding-left: 10px;
        }}
        .summary {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin: 20px 0;
        }}
        .summary-card {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        .summary-card h3 {{
            margin: 0 0 10px 0;
            font-size: 14px;
            opacity: 0.9;
        }}
        .summary-card .value {{
            font-size: 32px;
            font-weight: bold;
            margin: 0;
        }}
        .score {{
            display: inline-block;
            padding: 5px 15px;
            border-radius: 20px;
            font-weight: bold;
            margin: 5px;
        }}
        .score-high {{
            background-color: #4CAF50;
            color: white;
        }}
        .score-medium {{
            background-color: #FF9800;
            color: white;
        }}
        .score-low {{
            background-color: #f44336;
            color: white;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
        }}
        th, td {{
            padding: 12px;
            text-align: left;
            border-bottom: 1px solid #ddd;
        }}
        th {{
            background-color: #4CAF50;
            color: white;
        }}
        tr:hover {{
            background-color: #f5f5f5;
        }}
        .recommendation {{
            background-color: #e3f2fd;
            padding: 15px;
            margin: 10px 0;
            border-left: 4px solid #2196F3;
            border-radius: 4px;
        }}
        .action {{
            background-color: #fff3e0;
            padding: 15px;
            margin: 10px 0;
            border-left: 4px solid #FF9800;
            border-radius: 4px;
        }}
        .timestamp {{
            color: #888;
            font-size: 12px;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>GEO + Local SEO Performance Report</h1>
        <p class="timestamp">Generated: {report_data.get('generated_at', datetime.now().isoformat())}</p>
        <p>Period: Last {days} days</p>
        
        {self._generate_summary_section(report_data)}
        {self._generate_geo_section(report_data)}
        {self._generate_local_seo_section(report_data)}
        {self._generate_recommendations_section(report_data)}
    </div>
</body>
</html>
        """
        
        if output_path:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(html)
            print(f"Report saved to: {output_path}")
        
        return html
    
    def _generate_summary_section(self, report_data: Dict) -> str:
        """Generate summary section HTML"""
        summary = report_data.get('summary', {})
        geo = summary.get('geo', {})
        local_seo = summary.get('local_seo', {})
        brand = summary.get('brand_visibility', {})
        
        return f"""
        <h2>Summary</h2>
        <div class="summary">
            <div class="summary-card">
                <h3>GEO Analyses</h3>
                <p class="value">{geo.get('total_analyses', 0)}</p>
                <p>Avg Score: {geo.get('avg_content_score', 0):.2f}</p>
            </div>
            <div class="summary-card">
                <h3>Local SEO Checks</h3>
                <p class="value">{local_seo.get('total_checks', 0)}</p>
                <p>Keywords: {local_seo.get('unique_keywords', 0)}</p>
            </div>
            <div class="summary-card">
                <h3>Locations Tracked</h3>
                <p class="value">{local_seo.get('unique_locations', 0)}</p>
            </div>
            <div class="summary-card">
                <h3>Brand Visibility</h3>
                <p class="value">{brand.get('total_checks', 0)}</p>
                <p>Brands: {brand.get('unique_brands', 0)}</p>
            </div>
        </div>
        """
    
    def _generate_geo_section(self, report_data: Dict) -> str:
        """Generate GEO analysis section HTML"""
        geo_history = report_data.get('geo_history', [])
        
        if not geo_history:
            return "<h2>GEO Analysis</h2><p>No GEO analysis data available.</p>"
        
        # Get latest analysis
        latest = geo_history[0] if geo_history else {}
        
        scores_html = ""
        if latest:
            scores = {
                'Content': latest.get('content_score', 0),
                'Clarity': latest.get('clarity_score', 0),
                'Structure': latest.get('structure_score', 0),
                'Comprehensiveness': latest.get('comprehensiveness_score', 0)
            }
            
            for name, score in scores.items():
                score_class = 'score-high' if score >= 0.7 else 'score-medium' if score >= 0.5 else 'score-low'
                scores_html += f'<span class="score {score_class}">{name}: {score:.2f}</span>'
        
        return f"""
        <h2>GEO Analysis</h2>
        <div>
            <h3>Latest Scores</h3>
            {scores_html}
        </div>
        <h3>History</h3>
        <table>
            <tr>
                <th>Date</th>
                <th>Content Score</th>
                <th>Clarity</th>
                <th>Structure</th>
                <th>Comprehensiveness</th>
            </tr>
            {''.join([f'''
            <tr>
                <td>{h.get('timestamp', '')[:10]}</td>
                <td>{h.get('content_score', 0):.2f}</td>
                <td>{h.get('clarity_score', 0):.2f}</td>
                <td>{h.get('structure_score', 0):.2f}</td>
                <td>{h.get('comprehensiveness_score', 0):.2f}</td>
            </tr>
            ''' for h in geo_history[:10]])}
        </table>
        """
    
    def _generate_local_seo_section(self, report_data: Dict) -> str:
        """Generate Local SEO section HTML"""
        ranking_history = report_data.get('ranking_history', {})
        
        if not ranking_history:
            return "<h2>Local SEO</h2><p>No Local SEO data available.</p>"
        
        tables_html = ""
        for key, history in list(ranking_history.items())[:5]:  # Limit to 5 for display
            keyword, location = key.split('_', 1) if '_' in key else (key, '')
            tables_html += f"""
            <h3>{keyword} - {location}</h3>
            <table>
                <tr>
                    <th>Date</th>
                    <th>Organic Rank</th>
                    <th>Local Pack Rank</th>
                    <th>Total Results</th>
                </tr>
                {''.join([f'''
                <tr>
                    <td>{h.get('timestamp', '')[:10]}</td>
                    <td>{h.get('organic_rank', 'N/A')}</td>
                    <td>{h.get('local_pack_rank', 'N/A')}</td>
                    <td>{h.get('total_results', 0)}</td>
                </tr>
                ''' for h in history[:10]])}
            </table>
            """
        
        return f"<h2>Local SEO Rankings</h2>{tables_html}"
    
    def _generate_recommendations_section(self, report_data: Dict) -> str:
        """Generate recommendations section HTML"""
        return """
        <h2>Recommendations</h2>
        <div class="recommendation">
            <strong>Content Optimization:</strong> Continue monitoring GEO scores and implement suggested improvements.
        </div>
        <div class="recommendation">
            <strong>Local SEO:</strong> Track ranking changes and optimize for local pack visibility.
        </div>
        <div class="action">
            <strong>Priority Action:</strong> Review low-scoring content and implement optimization strategies.
        </div>
        """
    
    def generate_ranking_trend_chart(
        self,
        keyword: str,
        location_str: str,
        days: int = 30,
        output_path: Optional[str] = None
    ):
        """Generate ranking trend chart"""
        df = self.database.get_ranking_trend(keyword, location_str, days)
        
        if df.empty:
            print(f"No data available for {keyword} in {location_str}")
            return
        
        fig, ax = plt.subplots(figsize=(12, 6))
        
        if 'organic_rank' in df.columns:
            ax.plot(df['timestamp'], df['organic_rank'], marker='o', label='Organic Rank', linewidth=2)
        
        if 'local_pack_rank' in df.columns:
            ax.plot(df['timestamp'], df['local_pack_rank'], marker='s', label='Local Pack Rank', linewidth=2)
        
        ax.set_xlabel('Date')
        ax.set_ylabel('Ranking Position')
        ax.set_title(f'Ranking Trend: {keyword} - {location_str}')
        ax.legend()
        ax.grid(True, alpha=0.3)
        ax.invert_yaxis()  # Lower rank number is better
        
        # Format x-axis dates
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
        ax.xaxis.set_major_locator(mdates.DayLocator(interval=max(1, days//10)))
        plt.xticks(rotation=45)
        
        plt.tight_layout()
        
        if output_path:
            plt.savefig(output_path, dpi=300, bbox_inches='tight')
            print(f"Chart saved to: {output_path}")
        else:
            plt.show()
        
        plt.close()
    
    def generate_geo_score_trend(
        self,
        content_id: str,
        days: int = 30,
        output_path: Optional[str] = None
    ):
        """Generate GEO score trend chart"""
        history = self.database.get_geo_history(content_id, days)
        
        if not history:
            print(f"No GEO history available for content: {content_id}")
            return
        
        df = pd.DataFrame(history)
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        df = df.sort_values('timestamp')
        
        fig, ax = plt.subplots(figsize=(12, 6))
        
        ax.plot(df['timestamp'], df['content_score'], marker='o', label='Content Score', linewidth=2)
        ax.plot(df['timestamp'], df['clarity_score'], marker='s', label='Clarity', linewidth=2)
        ax.plot(df['timestamp'], df['structure_score'], marker='^', label='Structure', linewidth=2)
        ax.plot(df['timestamp'], df['comprehensiveness_score'], marker='d', label='Comprehensiveness', linewidth=2)
        
        ax.set_xlabel('Date')
        ax.set_ylabel('Score (0-1)')
        ax.set_title(f'GEO Score Trend - Content: {content_id}')
        ax.legend()
        ax.grid(True, alpha=0.3)
        ax.set_ylim(0, 1)
        
        # Format x-axis dates
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
        ax.xaxis.set_major_locator(mdates.DayLocator(interval=max(1, days//10)))
        plt.xticks(rotation=45)
        
        plt.tight_layout()
        
        if output_path:
            plt.savefig(output_path, dpi=300, bbox_inches='tight')
            print(f"Chart saved to: {output_path}")
        else:
            plt.show()
        
        plt.close()


def main():
    """Example usage"""
    from unified_geo_local_seo import UnifiedGEOLocalSEO
    
    print("Report Generator - Example Usage\n")
    
    # Initialize system
    system = UnifiedGEOLocalSEO()
    
    # Create report generator
    generator = ReportGenerator(system)
    
    # Generate HTML report
    print("Generating HTML report...")
    html = generator.generate_html_report(days=7, output_path="performance_report.html")
    print("HTML report generated!")
    
    system.close()


if __name__ == "__main__":
    main()

