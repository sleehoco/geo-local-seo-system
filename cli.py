"""
Command-line interface for GEO Optimizer
"""

import argparse
import json
import sys
from pathlib import Path
from geo_optimizer import GEOOptimizer, GEOOptimizationConfig


def analyze_command(args):
    """Handle the analyze command"""
    optimizer = GEOOptimizer(config=GEOOptimizationConfig(
        model=args.model,
        temperature=args.temperature
    ))
    
    if args.file:
        with open(args.file, 'r', encoding='utf-8') as f:
            content = f.read()
    else:
        content = args.content
    
    if not content:
        print("Error: No content provided. Use --content or --file")
        sys.exit(1)
    
    analysis = optimizer.analyze_content(content, args.context)
    
    if args.output:
        output = {
            "content_score": analysis.content_score,
            "clarity_score": analysis.clarity_score,
            "structure_score": analysis.structure_score,
            "comprehensiveness_score": analysis.comprehensiveness_score,
            "suggestions": analysis.suggestions,
            "metadata": analysis.metadata
        }
        with open(args.output, 'w', encoding='utf-8') as f:
            json.dump(output, f, indent=2)
        print(f"Analysis saved to {args.output}")
    else:
        print("\n" + "="*60)
        print("GEO Analysis Results")
        print("="*60)
        print(f"\nContent Score: {analysis.content_score:.2f}/1.0")
        print(f"Clarity Score: {analysis.clarity_score:.2f}/1.0")
        print(f"Structure Score: {analysis.structure_score:.2f}/1.0")
        print(f"Comprehensiveness Score: {analysis.comprehensiveness_score:.2f}/1.0")
        print("\nSuggestions:")
        for i, suggestion in enumerate(analysis.suggestions, 1):
            print(f"  {i}. {suggestion}")


def optimize_command(args):
    """Handle the optimize command"""
    optimizer = GEOOptimizer(config=GEOOptimizationConfig(
        model=args.model,
        temperature=args.temperature,
        max_tokens=args.max_tokens
    ))
    
    if args.file:
        with open(args.file, 'r', encoding='utf-8') as f:
            content = f.read()
    else:
        content = args.content
    
    if not content:
        print("Error: No content provided. Use --content or --file")
        sys.exit(1)
    
    focus_areas = args.focus.split(',') if args.focus else None
    optimized = optimizer.optimize_content(content, args.context, focus_areas)
    
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(optimized)
        print(f"Optimized content saved to {args.output}")
    else:
        print("\n" + "="*60)
        print("Optimized Content")
        print("="*60)
        print("\n" + optimized)


def analyze_and_optimize_command(args):
    """Handle the analyze-and-optimize command"""
    optimizer = GEOOptimizer(config=GEOOptimizationConfig(
        model=args.model,
        temperature=args.temperature,
        max_tokens=args.max_tokens
    ))
    
    if args.file:
        with open(args.file, 'r', encoding='utf-8') as f:
            content = f.read()
    else:
        content = args.content
    
    if not content:
        print("Error: No content provided. Use --content or --file")
        sys.exit(1)
    
    result = optimizer.analyze_and_optimize(content, args.context)
    
    if args.output:
        output = {
            "analysis": {
                "content_score": result.content_score,
                "clarity_score": result.clarity_score,
                "structure_score": result.structure_score,
                "comprehensiveness_score": result.comprehensiveness_score,
                "suggestions": result.suggestions,
                "metadata": result.metadata
            },
            "optimized_content": result.optimized_content
        }
        with open(args.output, 'w', encoding='utf-8') as f:
            json.dump(output, f, indent=2)
        print(f"Results saved to {args.output}")
    else:
        print("\n" + "="*60)
        print("GEO Analysis Results")
        print("="*60)
        print(f"\nContent Score: {result.content_score:.2f}/1.0")
        print(f"Clarity Score: {result.clarity_score:.2f}/1.0")
        print(f"Structure Score: {result.structure_score:.2f}/1.0")
        print(f"Comprehensiveness Score: {result.comprehensiveness_score:.2f}/1.0")
        print("\nSuggestions:")
        for i, suggestion in enumerate(result.suggestions, 1):
            print(f"  {i}. {suggestion}")
        
        print("\n" + "="*60)
        print("Optimized Content")
        print("="*60)
        print("\n" + result.optimized_content)


def generate_command(args):
    """Handle the generate command"""
    optimizer = GEOOptimizer(config=GEOOptimizationConfig(
        model=args.model,
        temperature=args.temperature,
        max_tokens=args.max_tokens
    ))
    
    requirements = None
    if args.requirements_file:
        with open(args.requirements_file, 'r', encoding='utf-8') as f:
            requirements = json.load(f)
    
    content = optimizer.generate_geo_optimized_content(
        args.topic,
        requirements,
        args.length
    )
    
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Generated content saved to {args.output}")
    else:
        print("\n" + "="*60)
        print("Generated GEO-Optimized Content")
        print("="*60)
        print("\n" + content)


def main():
    parser = argparse.ArgumentParser(
        description="LLM-based Generative Engine Optimization (GEO) Tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Analyze content from a file
  python cli.py analyze --file content.txt

  # Optimize content
  python cli.py optimize --content "Your content here"

  # Analyze and optimize in one step
  python cli.py analyze-and-optimize --file content.txt --output result.json

  # Generate new GEO-optimized content
  python cli.py generate --topic "Machine Learning Basics" --length long
        """
    )
    
    # Global arguments
    parser.add_argument('--model', default='gpt-4-turbo-preview',
                       help='OpenAI model to use (default: gpt-4-turbo-preview)')
    parser.add_argument('--temperature', type=float, default=0.7,
                       help='Temperature for generation (default: 0.7)')
    parser.add_argument('--max-tokens', type=int, default=2000,
                       help='Maximum tokens for generation (default: 2000)')
    
    subparsers = parser.add_subparsers(dest='command', help='Command to execute')
    
    # Analyze command
    analyze_parser = subparsers.add_parser('analyze', help='Analyze content for GEO')
    analyze_parser.add_argument('--content', help='Content to analyze')
    analyze_parser.add_argument('--file', help='File containing content to analyze')
    analyze_parser.add_argument('--context', help='Additional context about the content')
    analyze_parser.add_argument('--output', help='Output file for JSON results')
    
    # Optimize command
    optimize_parser = subparsers.add_parser('optimize', help='Optimize content for GEO')
    optimize_parser.add_argument('--content', help='Content to optimize')
    optimize_parser.add_argument('--file', help='File containing content to optimize')
    optimize_parser.add_argument('--context', help='Additional context about the content')
    optimize_parser.add_argument('--focus', help='Comma-separated focus areas (e.g., clarity,structure)')
    optimize_parser.add_argument('--output', help='Output file for optimized content')
    
    # Analyze and optimize command
    ao_parser = subparsers.add_parser('analyze-and-optimize', 
                                     help='Analyze and optimize content in one step')
    ao_parser.add_argument('--content', help='Content to analyze and optimize')
    ao_parser.add_argument('--file', help='File containing content')
    ao_parser.add_argument('--context', help='Additional context about the content')
    ao_parser.add_argument('--output', help='Output file for JSON results')
    
    # Generate command
    generate_parser = subparsers.add_parser('generate', help='Generate new GEO-optimized content')
    generate_parser.add_argument('--topic', required=True, help='Topic to write about')
    generate_parser.add_argument('--length', choices=['short', 'medium', 'long'], 
                                default='medium', help='Desired content length')
    generate_parser.add_argument('--requirements-file', help='JSON file with requirements')
    generate_parser.add_argument('--output', help='Output file for generated content')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    try:
        if args.command == 'analyze':
            analyze_command(args)
        elif args.command == 'optimize':
            optimize_command(args)
        elif args.command == 'analyze-and-optimize':
            analyze_and_optimize_command(args)
        elif args.command == 'generate':
            generate_command(args)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

