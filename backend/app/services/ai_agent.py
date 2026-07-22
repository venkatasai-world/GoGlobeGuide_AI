import json
from typing import Type, TypeVar
from pydantic import BaseModel
from groq import AsyncGroq
from app.core.config import settings
from app.core.logger import logger

T = TypeVar('T', bound=BaseModel)

class AIAgent:
    def __init__(self):
        # Initialize Async Groq client for fast parallel generation
        self.client = AsyncGroq(api_key=settings.GROQ_API_KEY)
        # Using LLaMA 3.1 8B Instant as requested
        self.model_name = "llama-3.1-8b-instant"

    async def generate_structured_data(self, prompt: str, schema_cls: Type[T]) -> T:
        """
        Generates structured data using Groq and validates it against a Pydantic schema.
        """
        try:
            # We explicitly ask Groq to return JSON matching the schema
            schema_json = schema_cls.model_json_schema()
            
            full_prompt = (
                f"{prompt}\n\n"
                f"You MUST respond STRICTLY in JSON format.\n"
                f"Your JSON MUST conform exactly to the following JSON Schema:\n"
                f"{json.dumps(schema_json, indent=2)}\n"
                f"Do NOT wrap the output in markdown code blocks. Output RAW JSON only."
            )
            
            # Use AsyncGroq for non-blocking parallel calls
            completion = await self.client.chat.completions.create(
                model=self.model_name,
                messages=[{"role": "user", "content": full_prompt}],
                temperature=0,
                response_format={"type": "json_object"}
            )
            
            text = completion.choices[0].message.content.strip()
            
            # Clean up response to ensure valid JSON (handling markdown code blocks if any)
            if text.startswith("```json"):
                text = text[7:]
            if text.startswith("```"):
                text = text[3:]
            if text.endswith("```"):
                text = text[:-3]
                
            data = json.loads(text.strip())
            return schema_cls(**data)
        except Exception as e:
            logger.error(f"AI Agent failed to generate data for {schema_cls.__name__}: {e}")
            raise

ai_agent = AIAgent()
