"""AI assistant for code analysis and optimization"""
import os
from typing import List, Optional, Dict, Any
import asyncio
import json
from dataclasses import dataclass
import logging

from anthropic import Anthropic
from openai import OpenAI
import google.generativeai as genai

logger = logging.getLogger(__name__)

@dataclass
class AIResponse:
    """Structured response from AI models"""
    content: str
    confidence: float
    model_name: str
    metadata: Dict[str, Any] = None

class AIAssistant:
    """Coordinates AI models for enhanced code assistance"""

    def __init__(self):
        self.anthropic = None
        self.openai = None
        self.gemini = None

        # Initialize available models
        self._setup_ai_clients()

    def _setup_ai_clients(self):
        """Setup AI clients based on available API keys"""
        if os.getenv("ANTHROPIC_API_KEY"):
            self.anthropic = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

        if os.getenv("OPENAI_API_KEY"):
            self.openai = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

        if os.getenv("GOOGLE_API_KEY"):
            genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
            self.gemini = genai

    async def analyze_code(self, code: str, context: str = "") -> List[AIResponse]:
        """Analyze code using available AI models"""
        tasks = []

        if self.anthropic:
            tasks.append(self._get_claude_analysis(code, context))
        if self.openai:
            tasks.append(self._get_openai_analysis(code, context))
        if self.gemini:
            tasks.append(self._get_gemini_analysis(code, context))

        responses = await asyncio.gather(*tasks, return_exceptions=True)
        return [r for r in responses if isinstance(r, AIResponse)]

    async def suggest_optimizations(self, code: str, metrics: Dict[str, Any] = None) -> List[AIResponse]:
        """Get optimization suggestions from available models"""
        tasks = []

        if self.anthropic:
            tasks.append(self._get_claude_optimization(code, metrics))
        if self.openai:
            tasks.append(self._get_openai_optimization(code, metrics))
        if self.gemini:
            tasks.append(self._get_gemini_optimization(code, metrics))

        responses = await asyncio.gather(*tasks, return_exceptions=True)
        return [r for r in responses if isinstance(r, AIResponse)]

    async def _get_claude_analysis(self, code: str, context: str) -> Optional[AIResponse]:
        """Get code analysis from Claude"""
        try:
            response = await self.anthropic.messages.create(
                model="claude-3-opus-20240229",
                max_tokens=2000,
                messages=[{
                    "role": "user",
                    "content": f"Analyze this code and suggest improvements. Context: {context}\n\nCode:\n{code}"
                }]
            )
            return AIResponse(
                content=response.content[0].text,
                confidence=0.9,
                model_name="claude-3-opus"
            )
        except Exception as e:
            logger.error(f"Claude analysis error: {str(e)}")
            return None

    async def _get_openai_analysis(self, code: str, context: str) -> Optional[AIResponse]:
        """Get code analysis from OpenAI"""
        try:
            # Non-async call for OpenAI
            response = self.openai.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are an expert code analyzer."},
                    {"role": "user", "content": f"Analyze this code and suggest improvements. Context: {context}\n\nCode:\n{code}"}
                ]
            )
            return AIResponse(
                content=response.choices[0].message.content,
                confidence=0.85,
                model_name="gpt-3.5-turbo"
            )
        except Exception as e:
            logger.error(f"OpenAI analysis error: {str(e)}")
            return None

    async def _get_gemini_analysis(self, code: str, context: str) -> Optional[AIResponse]:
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
            logger.error(f"Gemini analysis error: {str(e)}")
            return None

    async def _get_claude_optimization(self, code: str, metrics: Dict[str, Any]) -> Optional[AIResponse]:
        """Get optimization suggestions from Claude"""
        try:
            metrics_str = json.dumps(metrics, indent=2) if metrics else "No metrics provided"
            response = await self.anthropic.messages.create(
                model="claude-3-5-sonnet-20241022",
                messages=[{
                    "role": "user",
                    "content": f"""Suggest optimizations for this code based on metrics:\n{metrics_str}\n\nCode:\n{code}"""
                }]
            )
            return AIResponse(
                content=response.content,
                confidence=0.9,
                model_name="claude-3",
                metadata={"metrics_analyzed": metrics}
            )
        except Exception as e:
            logger.error(f"Claude optimization error: {str(e)}")
            return None

    async def _get_openai_optimization(self, code: str, metrics: Dict[str, Any]) -> Optional[AIResponse]:
        """Get optimization suggestions from OpenAI"""
        try:
            metrics_str = json.dumps(metrics, indent=2) if metrics else "No metrics provided"
            response = await self.openai.chat.completions.create(
                model="gpt-4-turbo-preview",
                messages=[
                    {"role": "system", "content": "You are an expert in code optimization."},
                    {"role": "user", "content": f"""Optimize this code based on metrics:\n{metrics_str}\n\nCode:\n{code}"""}
                ]
            )
            return AIResponse(
                content=response.choices[0].message.content,
                confidence=0.85,
                model_name="gpt-4-turbo",
                metadata={"metrics_analyzed": metrics}
            )
        except Exception as e:
            logger.error(f"OpenAI optimization error: {str(e)}")
            return None

    async def _get_gemini_optimization(self, code: str, metrics: Dict[str, Any]) -> Optional[AIResponse]:
        """Get optimization suggestions from Gemini"""
        try:
            metrics_str = json.dumps(metrics, indent=2) if metrics else "No metrics provided"
            model = self.gemini.GenerativeModel('gemini-pro')
            response = await model.generate_content(
                f"""Optimize this code based on metrics:\n{metrics_str}\n\nCode:\n{code}"""
            )
            return AIResponse(
                content=response.text,
                confidence=0.8,
                model_name="gemini-pro",
                metadata={"metrics_analyzed": metrics}
            )
        except Exception as e:
            logger.error(f"Gemini optimization error: {str(e)}")
            return None

# Global instance
ai_assistant = AIAssistant()