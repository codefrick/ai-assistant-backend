"""
AI-powered summarizer using OpenAI to generate human-readable summaries
"""
import google.generativeai as genai  # Changed from openai import
from typing import Dict, Any
from app.core.config import settings
import re


class AISummarizer:
    """Generate summaries using Google Gemini AI"""
    
    def __init__(self):
        genai.configure(api_key=settings.GEMINI_API_KEY)
        self.model = genai.GenerativeModel('gemini-pro')
    
    def summarize(self, data: Dict[str, Any], query: str) -> str:
        """
        Generate a human-readable summary of the data
        Args:
            data: Dictionary containing aggregated data from APIs
            query: Original user query
        Returns:
            Human-readable summary string
        """
        try:
            # Create a structured prompt
            prompt = f"""You are an AI assistant analyzing business data. 
            
User Query: {query}

Data Retrieved:
{self._format_data(data)}

Please provide a concise, professional summary that:
1. Directly answers the user's query
2. Highlights key metrics and numbers
3. Notes any issues or areas of concern
4. Is written in a friendly, business-appropriate tone

Keep the summary under 150 words."""

            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a helpful business intelligence assistant."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=300
            )
            
            return response.choices[0].message.content.strip()
        
        except Exception as e:
            return f"Summary unavailable. Raw data: {str(data)[:200]}..."
    
    def _format_data(self, data: Dict[str, Any]) -> str:
        """Format data dictionary for LLM consumption"""
        formatted = []
        for source, content in data.items():
            if isinstance(content, dict) and "error" not in content:
                formatted.append(f"\n{source.upper()}:\n{self._dict_to_text(content)}")
        return "\n".join(formatted) if formatted else "No data available"
    
    def _dict_to_text(self, d: Dict, indent: int = 0) -> str:
        """Convert dictionary to readable text"""
        lines = []
        for k, v in d.items():
            if isinstance(v, dict):
                lines.append(f"{'  ' * indent}- {k}:")
                lines.append(self._dict_to_text(v, indent + 1))
            elif isinstance(v, list):
                lines.append(f"{'  ' * indent}- {k}: {len(v)} items")
            else:
                lines.append(f"{'  ' * indent}- {k}: {v}")
        return "\n".join(lines)


