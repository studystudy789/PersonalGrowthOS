import json
import logging
from typing import Dict, Any

from openai import OpenAI, OpenAIError

from app.config import config
from app.prompts.growth_prompt import get_growth_prompt
from app.schemas.growth import GrowthResponse

logger = logging.getLogger(__name__)


class DeepSeekService:
    def __init__(self):
        config.validate()
        self.client = OpenAI(
            api_key=config.DEEPSEEK_API_KEY,
            base_url=config.DEEPSEEK_API_BASE
        )
        self.model = config.DEEPSEEK_MODEL
    
    def generate_growth_content(self, goal: str, content: str) -> GrowthResponse:
        """Generate structured growth content from user goal and raw content."""
        prompt = get_growth_prompt(goal, content)
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an AI Growth Coach that helps users achieve their long-term growth goals."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=1500,
                response_format={"type": "json_object"}
            )
            ai_output = response.choices[0].message.content.strip()
            
        except OpenAIError as e:
            logger.error(f"DeepSeek API error: {e}")
            raise ValueError("AI service temporarily unavailable")
        except Exception as e:
            logger.error(f"Unexpected error during AI call: {e}")
            raise ValueError("Failed to generate growth content")
        
        # Parse and validate AI response
        try:
            data = json.loads(ai_output)
        except json.JSONDecodeError:
            # Try to extract JSON if wrapped in markdown or other text
            data = self._extract_json_from_text(ai_output)
        
        # Convert to GrowthResponse
        try:
            return GrowthResponse(**data)
        except Exception as e:
            logger.error(f"Invalid AI response format: {e}, data: {data}")
            raise ValueError("AI returned invalid response format")
    
    def _extract_json_from_text(self, text: str) -> Dict[str, Any]:
        """Attempt to extract JSON from potentially wrapped text."""
        import re
        
        # Try to find JSON object between curly braces
        json_pattern = r'\{[^{}]*\}'
        matches = re.findall(json_pattern, text, re.DOTALL)
        if matches:
            # Take the longest match (most likely the JSON)
            best_match = max(matches, key=len)
            try:
                return json.loads(best_match)
            except json.JSONDecodeError:
                pass
        
        # If no JSON found, raise error
        raise ValueError("AI response does not contain valid JSON")