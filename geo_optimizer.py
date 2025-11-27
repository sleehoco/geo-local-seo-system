"""
LLM-based Generative Engine Optimization (GEO) System

This module provides tools for optimizing content for generative AI engines
like ChatGPT, Perplexity, and other AI-powered search systems.
"""

import os
import json
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict
from openai import OpenAI
from dotenv import load_dotenv
import tiktoken

load_dotenv()


@dataclass
class GEOAnalysis:
    """Results from GEO analysis of content"""
    content_score: float
    clarity_score: float
    structure_score: float
    comprehensiveness_score: float
    suggestions: List[str]
    optimized_content: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None


@dataclass
class GEOOptimizationConfig:
    """Configuration for GEO optimization"""
    model: str = "gpt-4-turbo-preview"
    temperature: float = 0.7
    max_tokens: int = 2000
    focus_areas: List[str] = None
    target_audience: Optional[str] = None
    
    def __post_init__(self):
        if self.focus_areas is None:
            self.focus_areas = [
                "clarity",
                "comprehensiveness",
                "structure",
                "factual_accuracy",
                "context_richness"
            ]


class GEOOptimizer:
    """
    LLM-based Generative Engine Optimizer
    
    Optimizes content for better retrieval and understanding by generative AI engines.
    """
    
    def __init__(self, api_key: Optional[str] = None, config: Optional[GEOOptimizationConfig] = None):
        """
        Initialize the GEO Optimizer
        
        Args:
            api_key: OpenAI API key (defaults to OPENAI_API_KEY env var)
            config: Configuration for optimization
        """
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OpenAI API key is required. Set OPENAI_API_KEY environment variable or pass api_key parameter.")
        
        self.client = OpenAI(api_key=self.api_key)
        self.config = config or GEOOptimizationConfig()
        self.encoding = tiktoken.encoding_for_model(self.config.model)
    
    def analyze_content(self, content: str, context: Optional[str] = None) -> GEOAnalysis:
        """
        Analyze content for GEO optimization opportunities
        
        Args:
            content: The content to analyze
            context: Optional context about the content (topic, purpose, etc.)
            
        Returns:
            GEOAnalysis object with scores and suggestions
        """
        analysis_prompt = self._build_analysis_prompt(content, context)
        
        response = self.client.chat.completions.create(
            model=self.config.model,
            messages=[
                {"role": "system", "content": self._get_system_prompt()},
                {"role": "user", "content": analysis_prompt}
            ],
            temperature=self.config.temperature,
            response_format={"type": "json_object"}
        )
        
        result = json.loads(response.choices[0].message.content)
        
        return GEOAnalysis(
            content_score=result.get("content_score", 0.0),
            clarity_score=result.get("clarity_score", 0.0),
            structure_score=result.get("structure_score", 0.0),
            comprehensiveness_score=result.get("comprehensiveness_score", 0.0),
            suggestions=result.get("suggestions", []),
            metadata=result.get("metadata", {})
        )
    
    def optimize_content(
        self, 
        content: str, 
        context: Optional[str] = None,
        focus_areas: Optional[List[str]] = None
    ) -> str:
        """
        Generate optimized version of content for generative engines
        
        Args:
            content: Original content to optimize
            context: Optional context about the content
            focus_areas: Specific areas to focus on (overrides config)
            
        Returns:
            Optimized content string
        """
        focus = focus_areas or self.config.focus_areas
        
        optimization_prompt = self._build_optimization_prompt(content, context, focus)
        
        response = self.client.chat.completions.create(
            model=self.config.model,
            messages=[
                {"role": "system", "content": self._get_optimization_system_prompt()},
                {"role": "user", "content": optimization_prompt}
            ],
            temperature=self.config.temperature,
            max_tokens=self.config.max_tokens
        )
        
        return response.choices[0].message.content.strip()
    
    def analyze_and_optimize(
        self, 
        content: str, 
        context: Optional[str] = None
    ) -> GEOAnalysis:
        """
        Perform both analysis and optimization in one call
        
        Args:
            content: Content to analyze and optimize
            context: Optional context about the content
            
        Returns:
            GEOAnalysis with optimized_content populated
        """
        analysis = self.analyze_content(content, context)
        optimized = self.optimize_content(content, context)
        
        analysis.optimized_content = optimized
        return analysis
    
    def generate_geo_optimized_content(
        self,
        topic: str,
        requirements: Optional[Dict[str, Any]] = None,
        length: Optional[str] = "medium"
    ) -> str:
        """
        Generate new content optimized for generative engines from scratch
        
        Args:
            topic: The topic to write about
            requirements: Optional requirements (style, tone, key points, etc.)
            length: Desired length ("short", "medium", "long")
            
        Returns:
            GEO-optimized content
        """
        generation_prompt = self._build_generation_prompt(topic, requirements, length)
        
        response = self.client.chat.completions.create(
            model=self.config.model,
            messages=[
                {"role": "system", "content": self._get_generation_system_prompt()},
                {"role": "user", "content": generation_prompt}
            ],
            temperature=self.config.temperature,
            max_tokens=self.config.max_tokens
        )
        
        return response.choices[0].message.content.strip()
    
    def _get_system_prompt(self) -> str:
        """Get the system prompt for analysis"""
        return """You are an expert in Generative Engine Optimization (GEO). Your task is to analyze content 
and evaluate how well it will perform when retrieved and used by generative AI engines like ChatGPT, Perplexity, 
and other AI-powered search systems.

Evaluate content based on:
1. Clarity: How clear and unambiguous is the information?
2. Structure: How well-organized and easy to parse is the content?
3. Comprehensiveness: How complete and thorough is the information?
4. Context richness: How much useful context is provided?
5. Factual accuracy: How accurate and verifiable is the information?

Provide scores (0-1) for each dimension and specific, actionable suggestions for improvement.
Return your analysis as JSON with the following structure:
{
    "content_score": <overall score 0-1>,
    "clarity_score": <0-1>,
    "structure_score": <0-1>,
    "comprehensiveness_score": <0-1>,
    "suggestions": [<list of specific suggestions>],
    "metadata": {<any additional insights>}
}"""
    
    def _get_optimization_system_prompt(self) -> str:
        """Get the system prompt for optimization"""
        return """You are an expert in Generative Engine Optimization (GEO). Your task is to optimize content 
for better retrieval and understanding by generative AI engines.

Optimized content should:
- Be clear, unambiguous, and well-structured
- Provide comprehensive information with proper context
- Use clear headings, lists, and formatting
- Include relevant keywords and concepts naturally
- Be factual, accurate, and verifiable
- Anticipate questions an AI might need to answer
- Include necessary context and background information

Return the optimized content directly, maintaining the core message while improving GEO performance."""
    
    def _get_generation_system_prompt(self) -> str:
        """Get the system prompt for content generation"""
        return """You are an expert content creator specializing in Generative Engine Optimization (GEO). 
Create content that is optimized for retrieval and use by generative AI engines.

Your content should be:
- Clear, comprehensive, and well-structured
- Rich in context and background information
- Factually accurate and verifiable
- Organized with clear headings and sections
- Anticipating questions users might ask
- Using natural language that AI systems can easily understand and summarize"""
    
    def _build_analysis_prompt(self, content: str, context: Optional[str] = None) -> str:
        """Build the analysis prompt"""
        prompt = f"""Analyze the following content for Generative Engine Optimization (GEO):

Content:
{content}
"""
        if context:
            prompt += f"\nContext: {context}\n"
        
        prompt += "\nProvide a detailed analysis with scores and specific suggestions for improvement."
        return prompt
    
    def _build_optimization_prompt(
        self, 
        content: str, 
        context: Optional[str] = None,
        focus_areas: Optional[List[str]] = None
    ) -> str:
        """Build the optimization prompt"""
        prompt = f"""Optimize the following content for Generative Engine Optimization (GEO):

Original Content:
{content}
"""
        if context:
            prompt += f"\nContext: {context}\n"
        
        if focus_areas:
            prompt += f"\nFocus on these areas: {', '.join(focus_areas)}\n"
        
        prompt += "\nProvide the optimized version of this content."
        return prompt
    
    def _build_generation_prompt(
        self,
        topic: str,
        requirements: Optional[Dict[str, Any]] = None,
        length: Optional[str] = "medium"
    ) -> str:
        """Build the content generation prompt"""
        prompt = f"""Create GEO-optimized content about: {topic}
"""
        if requirements:
            prompt += f"\nRequirements:\n{json.dumps(requirements, indent=2)}\n"
        
        prompt += f"\nLength: {length}\n"
        prompt += "\nCreate comprehensive, well-structured content optimized for generative AI engines."
        return prompt
    
    def get_token_count(self, text: str) -> int:
        """Get the token count for a text string"""
        return len(self.encoding.encode(text))
    
    def batch_analyze(self, contents: List[str]) -> List[GEOAnalysis]:
        """Analyze multiple content pieces"""
        return [self.analyze_content(content) for content in contents]


def main():
    """Example usage of the GEO Optimizer"""
    print("GEO Optimizer - Example Usage\n")
    
    # Initialize optimizer
    try:
        optimizer = GEOOptimizer()
    except ValueError as e:
        print(f"Error: {e}")
        print("\nPlease set your OPENAI_API_KEY environment variable.")
        return
    
    # Example content to optimize
    example_content = """
    Python is a programming language. It's used for many things.
    You can write code with it. It's popular.
    """
    
    print("Original Content:")
    print(example_content)
    print("\n" + "="*50 + "\n")
    
    # Analyze content
    print("Analyzing content...")
    analysis = optimizer.analyze_content(example_content)
    
    print(f"Content Score: {analysis.content_score:.2f}")
    print(f"Clarity Score: {analysis.clarity_score:.2f}")
    print(f"Structure Score: {analysis.structure_score:.2f}")
    print(f"Comprehensiveness Score: {analysis.comprehensiveness_score:.2f}")
    print("\nSuggestions:")
    for i, suggestion in enumerate(analysis.suggestions, 1):
        print(f"{i}. {suggestion}")
    
    print("\n" + "="*50 + "\n")
    
    # Optimize content
    print("Generating optimized version...")
    optimized = optimizer.optimize_content(example_content)
    
    print("Optimized Content:")
    print(optimized)


if __name__ == "__main__":
    main()

