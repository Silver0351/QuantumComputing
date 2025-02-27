import os
from typing import List, Optional, Dict, Any
import asyncio
import json

from anthropic import Anthropic
from openai import OpenAI
import google.generativeai as genai
from dataclasses import dataclass

@dataclass
class AIResponse:
    """Structured response from AI models"""
    content: str
    confidence: float
    model_name: str
    metadata: Dict[str, Any] = None

class MultiAIAssistant:
    """Coordinates multiple AI models for enhanced code assistance"""

    def __init__(self):
        # Initialize AI clients
        self.anthropic = None
        self.openai = None
        self.gemini = None
        self.grok = None

        # Initialize available models
        self._setup_ai_clients()

    def _setup_ai_clients(self):
        """Setup AI clients based on available API keys"""
        # Setup Claude (Anthropic)
        if os.getenv("ANTHROPIC_API_KEY"):
            self.anthropic = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

        # Setup OpenAI
        if os.getenv("OPENAI_API_KEY"):
            self.openai = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

        # Setup Gemini
        if os.getenv("GOOGLE_API_KEY"):
            genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
            self.gemini = genai

        # Setup Grok (using OpenAI-compatible endpoint)
        if os.getenv("XAI_API_KEY"):
            self.grok = OpenAI(
                base_url="https://api.x.ai/v1",
                api_key=os.getenv("XAI_API_KEY")
            )

    async def analyze_code(self, code: str, context: str = "") -> List[AIResponse]:
        """Analyze code using multiple AI models in parallel"""
        tasks = []

        if self.anthropic:
            tasks.append(self._get_claude_analysis(code, context))
        if self.openai:
            tasks.append(self._get_openai_analysis(code, context))
        if self.gemini:
            tasks.append(self._get_gemini_analysis(code, context))
        if self.grok:
            tasks.append(self._get_grok_analysis(code, context))

        responses = await asyncio.gather(*tasks, return_exceptions=True)
        return [r for r in responses if isinstance(r, AIResponse)]

    async def suggest_optimizations(self, code: str, metrics: Dict[str, Any] = None) -> List[AIResponse]:
        """Get optimization suggestions from multiple AI models"""
        tasks = []

        if self.anthropic:
            tasks.append(self._get_claude_optimization(code, metrics))
        if self.openai:
            tasks.append(self._get_openai_optimization(code, metrics))
        if self.gemini:
            tasks.append(self._get_gemini_optimization(code, metrics))
        if self.grok:
            tasks.append(self._get_grok_optimization(code, metrics))

        responses = await asyncio.gather(*tasks, return_exceptions=True)
        return [r for r in responses if isinstance(r, AIResponse)]

    async def index_management_advice(self, data_stats: Dict[str, Any]) -> List[AIResponse]:
        """Get advice on data storage and retrieval optimization"""
        tasks = []

        if self.anthropic:
            tasks.append(self._get_claude_index_advice(data_stats))
        if self.openai:
            tasks.append(self._get_openai_index_advice(data_stats))
        if self.gemini:
            tasks.append(self._get_gemini_index_advice(data_stats))
        if self.grok:
            tasks.append(self._get_grok_index_advice(data_stats))

        responses = await asyncio.gather(*tasks, return_exceptions=True)
        return [r for r in responses if isinstance(r, AIResponse)]

    async def _get_claude_analysis(self, code: str, context: str) -> AIResponse:
        """Get code analysis from Claude"""
        try:
            response = await self.anthropic.messages.create(
                model="claude-3-5-sonnet-20241022",  # Latest model as of Feb 2025
                messages=[{
                    "role": "user",
                    "content": f"Analyze this code and suggest improvements. Context: {context}\n\nCode:\n{code}"
                }]
            )
            return AIResponse(
                content=response.content,
                confidence=0.9,  # Claude typically provides high-quality responses
                model_name="claude-3"
            )
        except Exception as e:
            print(f"Claude analysis error: {str(e)}")
            return None

    async def _get_openai_analysis(self, code: str, context: str) -> AIResponse:
        """Get code analysis from OpenAI"""
        try:
            response = await self.openai.chat.completions.create(
                model="gpt-4-turbo-preview",
                messages=[
                    {"role": "system", "content": "You are an expert code analyzer."},
                    {"role": "user", "content": f"Analyze this code and suggest improvements. Context: {context}\n\nCode:\n{code}"}
                ]
            )
            return AIResponse(
                content=response.choices[0].message.content,
                confidence=0.85,
                model_name="gpt-4-turbo"
            )
        except Exception as e:
            print(f"OpenAI analysis error: {str(e)}")
            return None

    async def _get_gemini_analysis(self, code: str, context: str) -> AIResponse:
        """Get code analysis from Gemini"""
        try:
            model = self.gemini.GenerativeModel('gemini-pro')
            response = await model.generate_content(
                f"Analyze this code and suggest improvements. Context: {context}\n\nCode:\n{code}"
            )
            return AIResponse(
                content=response.text,
                confidence=0.8,
                model_name="gemini-pro"
            )
        except Exception as e:
            print(f"Gemini analysis error: {str(e)}")
            return None

    async def _get_grok_analysis(self, code: str, context: str) -> AIResponse:
        """Get code analysis from Grok"""
        try:
            response = await self.grok.chat.completions.create(
                model="grok-2-1212",
                messages=[{
                    "role": "user",
                    "content": f"Analyze this code and suggest improvements. Context: {context}\n\nCode:\n{code}"
                }]
            )
            return AIResponse(
                content=response.choices[0].message.content,
                confidence=0.75,
                model_name="grok-2"
            )
        except Exception as e:
            print(f"Grok analysis error: {str(e)}")
            return None

    async def _get_claude_optimization(self, code: str, metrics: Dict[str, Any]) -> AIResponse:
        """Get optimization suggestions from Claude"""
        try:
            metrics_str = json.dumps(metrics, indent=2) if metrics else "No metrics provided"
            response = await self.anthropic.messages.create(
                model="claude-3-5-sonnet-20241022",
                messages=[{
                    "role": "user",
                    "content": f"""Suggest optimizations for this code based on the following metrics:

                    Metrics:
                    {metrics_str}

                    Code:
                    {code}

                    Focus on:
                    1. Performance improvements
                    2. Memory optimization
                    3. Algorithm efficiency
                    4. Resource utilization
                    """
                }]
            )
            return AIResponse(
                content=response.content,
                confidence=0.9,
                model_name="claude-3",
                metadata={"metrics_analyzed": metrics}
            )
        except Exception as e:
            print(f"Claude optimization error: {str(e)}")
            return None

    async def _get_openai_optimization(self, code: str, metrics: Dict[str, Any]) -> AIResponse:
        """Get optimization suggestions from OpenAI"""
        try:
            metrics_str = json.dumps(metrics, indent=2) if metrics else "No metrics provided"
            response = await self.openai.chat.completions.create(
                model="gpt-4-turbo-preview",
                messages=[
                    {"role": "system", "content": "You are an expert in code optimization and performance tuning."},
                    {"role": "user", "content": f"""Optimize this code based on the following metrics:

                    Metrics:
                    {metrics_str}

                    Code:
                    {code}

                    Provide specific optimization suggestions focusing on performance and efficiency.
                    """}
                ]
            )
            return AIResponse(
                content=response.choices[0].message.content,
                confidence=0.85,
                model_name="gpt-4-turbo",
                metadata={"metrics_analyzed": metrics}
            )
        except Exception as e:
            print(f"OpenAI optimization error: {str(e)}")
            return None

    async def _get_gemini_optimization(self, code: str, metrics: Dict[str, Any]) -> AIResponse:
        """Get optimization suggestions from Gemini"""
        try:
            metrics_str = json.dumps(metrics, indent=2) if metrics else "No metrics provided"
            model = self.gemini.GenerativeModel('gemini-pro')
            response = await model.generate_content(
                f"""Optimize this code based on the following metrics:

                Metrics:
                {metrics_str}

                Code:
                {code}

                Provide specific optimization suggestions focusing on performance and efficiency.
                """
            )
            return AIResponse(
                content=response.text,
                confidence=0.8,
                model_name="gemini-pro",
                metadata={"metrics_analyzed": metrics}
            )
        except Exception as e:
            print(f"Gemini optimization error: {str(e)}")
            return None

    async def _get_grok_optimization(self, code: str, metrics: Dict[str, Any]) -> AIResponse:
        """Get optimization suggestions from Grok"""
        try:
            metrics_str = json.dumps(metrics, indent=2) if metrics else "No metrics provided"
            response = await self.grok.chat.completions.create(
                model="grok-2-1212",
                messages=[{
                    "role": "user",
                    "content": f"""Optimize this code based on the following metrics:

                    Metrics:
                    {metrics_str}

                    Code:
                    {code}

                    Provide specific optimization suggestions focusing on performance and efficiency.
                    """
                }]
            )
            return AIResponse(
                content=response.choices[0].message.content,
                confidence=0.75,
                model_name="grok-2",
                metadata={"metrics_analyzed": metrics}
            )
        except Exception as e:
            print(f"Grok optimization error: {str(e)}")
            return None

    async def _get_claude_index_advice(self, data_stats: Dict[str, Any]) -> AIResponse:
        """Get index management advice from Claude"""
        try:
            stats_str = json.dumps(data_stats, indent=2)
            response = await self.anthropic.messages.create(
                model="claude-3-5-sonnet-20241022",
                messages=[{
                    "role": "user",
                    "content": f"""Analyze these data statistics and suggest optimal indexing strategies:

                    Data Statistics:
                    {stats_str}

                    Consider:
                    1. Index structures
                    2. Storage optimization
                    3. Retrieval efficiency
                    4. Memory usage
                    """
                }]
            )
            return AIResponse(
                content=response.content,
                confidence=0.9,
                model_name="claude-3",
                metadata={"analyzed_stats": data_stats}
            )
        except Exception as e:
            print(f"Claude index advice error: {str(e)}")
            return None

    async def _get_openai_index_advice(self, data_stats: Dict[str, Any]) -> AIResponse:
        """Get index management advice from OpenAI"""
        try:
            stats_str = json.dumps(data_stats, indent=2)
            response = await self.openai.chat.completions.create(
                model="gpt-4-turbo-preview",
                messages=[
                    {"role": "system", "content": "You are an expert in database indexing and data structure optimization."},
                    {"role": "user", "content": f"""Analyze these data statistics and suggest optimal indexing strategies:

                    Data Statistics:
                    {stats_str}

                    Provide specific recommendations for index structures and storage optimization.
                    """}
                ]
            )
            return AIResponse(
                content=response.choices[0].message.content,
                confidence=0.85,
                model_name="gpt-4-turbo",
                metadata={"analyzed_stats": data_stats}
            )
        except Exception as e:
            print(f"OpenAI index advice error: {str(e)}")
            return None

    async def _get_gemini_index_advice(self, data_stats: Dict[str, Any]) -> AIResponse:
        """Get index management advice from Gemini"""
        try:
            stats_str = json.dumps(data_stats, indent=2)
            model = self.gemini.GenerativeModel('gemini-pro')
            response = await model.generate_content(
                f"""Analyze these data statistics and suggest optimal indexing strategies:

                Data Statistics:
                {stats_str}

                Provide specific recommendations for index structures and storage optimization.
                """
            )
            return AIResponse(
                content=response.text,
                confidence=0.8,
                model_name="gemini-pro",
                metadata={"analyzed_stats": data_stats}
            )
        except Exception as e:
            print(f"Gemini index advice error: {str(e)}")
            return None

    async def _get_grok_index_advice(self, data_stats: Dict[str, Any]) -> AIResponse:
        """Get index management advice from Grok"""
        try:
            stats_str = json.dumps(data_stats, indent=2)
            response = await self.grok.chat.completions.create(
                model="grok-2-1212",
                messages=[{
                    "role": "user",
                    "content": f"""Analyze these data statistics and suggest optimal indexing strategies:

                    Data Statistics:
                    {stats_str}

                    Provide specific recommendations for index structures and storage optimization.
                    """
                }]
            )
            return AIResponse(
                content=response.choices[0].message.content,
                confidence=0.75,
                model_name="grok-2",
                metadata={"analyzed_stats": data_stats}
            )
        except Exception as e:
            print(f"Grok index advice error: {str(e)}")
            return None