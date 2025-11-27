"""
Enhanced CLI for Unified GEO + Local SEO System

Command-line interface with full monitoring and tracking capabilities.
"""

import argparse
import json
import sys
from pathlib import Path
from datetime import datetime

from unified_geo_local_seo import UnifiedGEOLocalSEO, Location, ContentLocationStrategy
from geo_optimizer import GEOOptimizationConfig
from reporting import ReportGenerator


def create_location(args) -> Location:
    """Create Location object from CLI arguments"""
    return Location(
        address=args.address,
        zip_code=args.zip_code,
        city=args.city,
        state=args.state,
        country=args.country or "United States"
    )


def analyze_command(args):
    """Handle unified analyze command"""
    system = UnifiedGEOLocalSEO()
    
    # Read content
    if args.file:
        with open(args.file, 'r', encoding='utf-8') as f:
            content = f.read()
    else:
        content = args.content
    
    if not content:
        print("Error: No content provided. Use --content or --file")
        sys.exit(1)
    
    # Create location
    location = create_location(args)
    
    # Get keywords
    keywords = args.keywords.split(',') if args.keywords else None
    
    # Perform analysis
    print("Analyzing content...")
    result = system.analyze_content_for_location(
        content,
        location,
        keywords=keywords,
        context=args.context
    )
    
    # Display results
    if args.output:
        output = {
            "content_id": result.content_id,
            "timestamp": result.timestamp.isoformat(),
            "geo_scores": result.geo_scores,
            "ranking_data": result.ranking_data,
            "recommendations": result.recommendations,
            "priority_actions": result.priority_actions
        }
        with open(args.output, 'w', encoding='utf-8') as f:
            json.dump(output, f, indent=2, default=str)
        print(f"Results saved to {args.output}")
    else:
        print("\n" + "="*60)
        print("Analysis Results")
        print("="*60)
        print(f"\nContent ID: {result.content_id}")
        print(f"\nGEO Scores:")
        for key, value in result.geo_scores.items():
            print(f"  {key}: {value:.2f}")
        
        if result.ranking_data:
            print(f"\nLocal SEO Rankings:")
            for keyword, data in result.ranking_data.items():
                print(f"  {keyword}:")
                print(f"    Organic results: {data.get('organic_count', 0)}")
                print(f"    Local pack: {data.get('local_pack_count', 0)}")
        
        print(f"\nRecommendations:")
        for rec in result.recommendations:
            print(f"  - {rec}")
        
        print(f"\nPriority Actions:")
        for action in result.priority_actions:
            print(f"  - {action}")
    
    system.close()


def optimize_command(args):
    """Handle optimize command"""
    system = UnifiedGEOLocalSEO()
    
    # Read content
    if args.file:
        with open(args.file, 'r', encoding='utf-8') as f:
            content = f.read()
    else:
        content = args.content
    
    if not content:
        print("Error: No content provided. Use --content or --file")
        sys.exit(1)
    
    # Create location
    location = create_location(args)
    
    # Get keywords
    keywords = args.keywords.split(',') if args.keywords else None
    
    # Optimize
    print("Optimizing content...")
    optimized, analysis = system.optimize_content_for_location(
        content,
        location,
        keywords=keywords,
        context=args.context,
        focus_areas=args.focus.split(',') if args.focus else None
    )
    
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(optimized)
        print(f"Optimized content saved to {args.output}")
    else:
        print("\n" + "="*60)
        print("Optimized Content")
        print("="*60)
        print("\n" + optimized)
    
    system.close()


def track_command(args):
    """Handle track command"""
    system = UnifiedGEOLocalSEO()
    
    location = create_location(args)
    
    print(f"Tracking ranking for '{args.keyword}' in {location.city or location.zip_code}...")
    result = system.track_ranking(args.keyword, location, args.url)
    
    print("\n" + "="*60)
    print("Ranking Analysis")
    print("="*60)
    print(f"Keyword: {result['keyword']}")
    print(f"Location: {result['location']}")
    print(f"Organic Rank: {result.get('organic_rank', 'Not ranking')}")
    print(f"Local Pack Rank: {result.get('local_pack_rank', 'Not ranking')}")
    print(f"Is Ranking: {result.get('is_ranking', False)}")
    
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            json.dump(result, f, indent=2, default=str)
        print(f"\nResults saved to {args.output}")
    
    system.close()


def report_command(args):
    """Handle report command"""
    system = UnifiedGEOLocalSEO()
    generator = ReportGenerator(system)
    
    print("Generating report...")
    
    if args.format == 'html':
        html = generator.generate_html_report(
            content_id=args.content_id,
            days=args.days,
            output_path=args.output or "report.html"
        )
        print(f"HTML report generated: {args.output or 'report.html'}")
    elif args.format == 'json':
        report = system.get_performance_report(
            content_id=args.content_id,
            days=args.days
        )
        output_path = args.output or "report.json"
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, default=str)
        print(f"JSON report generated: {output_path}")
    else:
        report = system.get_performance_report(
            content_id=args.content_id,
            days=args.days
        )
        print("\n" + "="*60)
        print("Performance Report")
        print("="*60)
        print(json.dumps(report, indent=2, default=str))
    
    system.close()


def trends_command(args):
    """Handle trends command"""
    system = UnifiedGEOLocalSEO()
    
    location = create_location(args)
    location_str = f"{location.city}, {location.state}" if location.city else location.zip_code or ""
    
    print(f"Getting ranking trends for '{args.keyword}' in {location_str}...")
    trend = system.get_ranking_trends(args.keyword, location, args.days)
    
    print("\n" + "="*60)
    print("Ranking Trends")
    print("="*60)
    print(json.dumps(trend, indent=2, default=str))
    
    if args.chart:
        generator = ReportGenerator(system)
        generator.generate_ranking_trend_chart(
            args.keyword,
            location_str,
            args.days,
            args.chart
        )
    
    system.close()


def monitor_command(args):
    """Handle monitor command"""
    system = UnifiedGEOLocalSEO()
    
    # Read content
    if args.file:
        with open(args.file, 'r', encoding='utf-8') as f:
            content = f.read()
    else:
        print("Error: --file required for monitoring")
        sys.exit(1)
    
    # Create locations
    locations = []
    if args.locations:
        for loc_str in args.locations.split(';'):
            parts = loc_str.split(',')
            if len(parts) >= 2:
                locations.append(Location(city=parts[0].strip(), state=parts[1].strip()))
    
    if not locations:
        print("Error: At least one location required (--locations)")
        sys.exit(1)
    
    # Create strategy
    import hashlib
    content_id = hashlib.md5(content.encode()).hexdigest()[:16]
    keywords = args.keywords.split(',') if args.keywords else []
    
    strategy = ContentLocationStrategy(
        content_id=content_id,
        target_locations=locations,
        target_keywords=keywords,
        optimization_priority=args.priority or "balanced",
        monitoring_enabled=True,
        monitoring_frequency=args.frequency or "daily"
    )
    
    system.monitor_content_strategy(strategy)
    print(f"Monitoring enabled for content: {content_id}")
    print(f"  Locations: {len(locations)}")
    print(f"  Keywords: {len(keywords)}")
    print(f"  Frequency: {strategy.monitoring_frequency}")
    
    system.close()


def main():
    parser = argparse.ArgumentParser(
        description="Unified GEO + Local SEO System with Monitoring",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Analyze content for location
  python enhanced_cli.py analyze --file content.txt --city "Philadelphia" --state "PA" --keywords "restaurants,local food"

  # Optimize content
  python enhanced_cli.py optimize --file content.txt --zip-code "19119" --output optimized.txt

  # Track ranking
  python enhanced_cli.py track --keyword "restaurants" --zip-code "19119" --url "https://example.com"

  # Generate report
  python enhanced_cli.py report --format html --days 30 --output report.html

  # View trends
  python enhanced_cli.py trends --keyword "restaurants" --city "Philadelphia" --state "PA" --days 30 --chart trend.png

  # Set up monitoring
  python enhanced_cli.py monitor --file content.txt --locations "Philadelphia,PA;New York,NY" --keywords "restaurants,food" --frequency daily
        """
    )
    
    # Common arguments
    location_group = argparse.ArgumentParser(add_help=False)
    location_group.add_argument('--address', help='Street address')
    location_group.add_argument('--zip-code', help='ZIP code')
    location_group.add_argument('--city', help='City name')
    location_group.add_argument('--state', help='State name')
    location_group.add_argument('--country', default='United States', help='Country name')
    
    subparsers = parser.add_subparsers(dest='command', help='Command to execute')
    
    # Analyze command
    analyze_parser = subparsers.add_parser('analyze', parents=[location_group], help='Analyze content')
    analyze_parser.add_argument('--content', help='Content to analyze')
    analyze_parser.add_argument('--file', help='File containing content')
    analyze_parser.add_argument('--keywords', help='Comma-separated keywords')
    analyze_parser.add_argument('--context', help='Additional context')
    analyze_parser.add_argument('--output', help='Output JSON file')
    
    # Optimize command
    optimize_parser = subparsers.add_parser('optimize', parents=[location_group], help='Optimize content')
    optimize_parser.add_argument('--content', help='Content to optimize')
    optimize_parser.add_argument('--file', help='File containing content')
    optimize_parser.add_argument('--keywords', help='Comma-separated keywords')
    optimize_parser.add_argument('--context', help='Additional context')
    optimize_parser.add_argument('--focus', help='Comma-separated focus areas')
    optimize_parser.add_argument('--output', help='Output file')
    
    # Track command
    track_parser = subparsers.add_parser('track', parents=[location_group], help='Track ranking')
    track_parser.add_argument('--keyword', required=True, help='Keyword to track')
    track_parser.add_argument('--url', required=True, help='Target URL')
    track_parser.add_argument('--output', help='Output JSON file')
    
    # Report command
    report_parser = subparsers.add_parser('report', help='Generate report')
    report_parser.add_argument('--content-id', help='Specific content ID')
    report_parser.add_argument('--days', type=int, default=30, help='Number of days')
    report_parser.add_argument('--format', choices=['html', 'json', 'text'], default='text', help='Report format')
    report_parser.add_argument('--output', help='Output file')
    
    # Trends command
    trends_parser = subparsers.add_parser('trends', parents=[location_group], help='View ranking trends')
    trends_parser.add_argument('--keyword', required=True, help='Keyword')
    trends_parser.add_argument('--days', type=int, default=30, help='Number of days')
    trends_parser.add_argument('--chart', help='Save chart to file')
    
    # Monitor command
    monitor_parser = subparsers.add_parser('monitor', help='Set up monitoring')
    monitor_parser.add_argument('--file', required=True, help='Content file')
    monitor_parser.add_argument('--locations', required=True, help='Semicolon-separated locations (city,state)')
    monitor_parser.add_argument('--keywords', help='Comma-separated keywords')
    monitor_parser.add_argument('--priority', choices=['geo', 'local_seo', 'balanced'], default='balanced')
    monitor_parser.add_argument('--frequency', default='daily', help='Monitoring frequency')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    try:
        if args.command == 'analyze':
            analyze_command(args)
        elif args.command == 'optimize':
            optimize_command(args)
        elif args.command == 'track':
            track_command(args)
        elif args.command == 'report':
            report_command(args)
        elif args.command == 'trends':
            trends_command(args)
        elif args.command == 'monitor':
            monitor_command(args)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()

