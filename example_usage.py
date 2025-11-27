"""
Example usage of the GEO Optimizer
"""

from geo_optimizer import GEOOptimizer, GEOOptimizationConfig


def example_1_basic_analysis():
    """Example: Basic content analysis"""
    print("="*60)
    print("Example 1: Basic Content Analysis")
    print("="*60)
    
    optimizer = GEOOptimizer()
    
    content = """
    Python is a programming language. It's used for many things.
    You can write code with it. It's popular.
    """
    
    analysis = optimizer.analyze_content(content)
    
    print(f"\nContent Score: {analysis.content_score:.2f}")
    print(f"Clarity Score: {analysis.clarity_score:.2f}")
    print(f"Structure Score: {analysis.structure_score:.2f}")
    print(f"Comprehensiveness Score: {analysis.comprehensiveness_score:.2f}")
    print("\nSuggestions:")
    for i, suggestion in enumerate(analysis.suggestions, 1):
        print(f"  {i}. {suggestion}")


def example_2_optimize_content():
    """Example: Optimize existing content"""
    print("\n" + "="*60)
    print("Example 2: Optimize Existing Content")
    print("="*60)
    
    optimizer = GEOOptimizer()
    
    original = """
    Machine learning is a type of AI. It uses algorithms. 
    It can learn from data. Many companies use it.
    """
    
    print("\nOriginal Content:")
    print(original)
    
    optimized = optimizer.optimize_content(
        original,
        context="Introduction to machine learning for beginners"
    )
    
    print("\nOptimized Content:")
    print(optimized)


def example_3_analyze_and_optimize():
    """Example: Analyze and optimize in one step"""
    print("\n" + "="*60)
    print("Example 3: Analyze and Optimize")
    print("="*60)
    
    optimizer = GEOOptimizer()
    
    content = """
    Blockchain technology enables decentralized systems. 
    It uses cryptography. Transactions are recorded in blocks.
    """
    
    result = optimizer.analyze_and_optimize(
        content,
        context="Technical explanation of blockchain"
    )
    
    print(f"\nAnalysis Scores:")
    print(f"  Overall: {result.content_score:.2f}")
    print(f"  Clarity: {result.clarity_score:.2f}")
    print(f"  Structure: {result.structure_score:.2f}")
    print(f"  Comprehensiveness: {result.comprehensiveness_score:.2f}")
    
    print("\nOptimized Content:")
    print(result.optimized_content)


def example_4_generate_content():
    """Example: Generate new GEO-optimized content"""
    print("\n" + "="*60)
    print("Example 4: Generate GEO-Optimized Content")
    print("="*60)
    
    optimizer = GEOOptimizer()
    
    content = optimizer.generate_geo_optimized_content(
        topic="Introduction to Neural Networks",
        requirements={
            "style": "educational",
            "tone": "clear and accessible",
            "key_points": [
                "What are neural networks",
                "How they work",
                "Common applications"
            ]
        },
        length="medium"
    )
    
    print("\nGenerated Content:")
    print(content)


def example_5_custom_config():
    """Example: Using custom configuration"""
    print("\n" + "="*60)
    print("Example 5: Custom Configuration")
    print("="*60)
    
    config = GEOOptimizationConfig(
        model="gpt-4-turbo-preview",
        temperature=0.5,  # Lower temperature for more focused output
        max_tokens=1500,
        focus_areas=["clarity", "comprehensiveness"]
    )
    
    optimizer = GEOOptimizer(config=config)
    
    content = "AI is changing the world. It's important."
    
    optimized = optimizer.optimize_content(content)
    
    print("\nOptimized Content (with custom config):")
    print(optimized)


def example_6_batch_analysis():
    """Example: Batch analysis of multiple content pieces"""
    print("\n" + "="*60)
    print("Example 6: Batch Analysis")
    print("="*60)
    
    optimizer = GEOOptimizer()
    
    contents = [
        "Python is a programming language.",
        "Machine learning uses algorithms to learn from data and make predictions.",
        "Blockchain is a distributed ledger technology."
    ]
    
    analyses = optimizer.batch_analyze(contents)
    
    for i, (content, analysis) in enumerate(zip(contents, analyses), 1):
        print(f"\nContent {i}: {content[:50]}...")
        print(f"  Score: {analysis.content_score:.2f}")
        print(f"  Suggestions: {len(analysis.suggestions)}")


if __name__ == "__main__":
    print("\nGEO Optimizer - Example Usage\n")
    
    try:
        # Run examples
        example_1_basic_analysis()
        example_2_optimize_content()
        example_3_analyze_and_optimize()
        example_4_generate_content()
        example_5_custom_config()
        example_6_batch_analysis()
        
        print("\n" + "="*60)
        print("All examples completed!")
        print("="*60)
        
    except ValueError as e:
        print(f"\nError: {e}")
        print("\nPlease set your OPENAI_API_KEY environment variable.")
    except Exception as e:
        print(f"\nError running examples: {e}")

