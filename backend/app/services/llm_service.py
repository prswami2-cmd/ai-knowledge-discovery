import logging
from typing import List, Dict, Optional
from app.core.config import settings

logger = logging.getLogger(__name__)

class LLMService:
    def __init__(self):
        try:
            from openai import OpenAI
            self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
            self.model = settings.OPENAI_MODEL
        except Exception as e:
            logger.error(f"Error initializing OpenAI client: {str(e)}")
            raise

    async def detect_conflicts(self, documents_text: Dict[str, str], focus_areas: List[str] = None) -> List[Dict]:
        """
        Detect conflicts between documents using LLM.
        """
        try:
            focus_instruction = ""
            if focus_areas:
                focus_instruction = f"Focus on these areas: {', '.join(focus_areas)}\n"

            prompt = f"""
Analyze the following documents and identify any conflicting or contradictory statements.
{focus_instruction}

Documents:
"""
            for doc_id, text in documents_text.items():
                prompt += f"\nDocument {doc_id}:\n{text}\n"

            prompt += """

Please identify:
1. Specific conflicting statements
2. Which documents contain each statement
3. The nature of the conflict (contradictory, outdated, different interpretation)
4. Confidence level (high/medium/low)

Return as structured list of conflicts.
"""

            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert analyst finding conflicts and contradictions in documents."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=2000
            )

            conflicts_text = response.choices[0].message.content
            
            # Parse conflicts (in production, use structured output)
            conflicts = [
                {
                    "conflict": conflicts_text,
                    "documents_involved": list(documents_text.keys()),
                    "confidence": "high"
                }
            ]

            return conflicts

        except Exception as e:
            logger.error(f"Error detecting conflicts: {str(e)}")
            raise

    async def generate_summary(self, documents_text: Dict[str, str], summary_type: str = "brief", max_length: int = 500) -> str:
        """
        Generate summary of documents using LLM.
        """
        try:
            length_instruction = {
                "brief": "Create a brief summary in 100-150 words",
                "detailed": "Create a detailed summary in 400-500 words",
                "executive": "Create an executive summary highlighting key points and recommendations"
            }.get(summary_type, "Create a summary")

            combined_text = " ".join(documents_text.values())
            
            prompt = f"""
{length_instruction} of the following text:

{combined_text}

Include:
- Key findings
- Important points
- Any critical information
"""

            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert document summarizer."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.5,
                max_tokens=max_length
            )

            summary = response.choices[0].message.content
            return summary

        except Exception as e:
            logger.error(f"Error generating summary: {str(e)}")
            raise

    async def generate_recommendations(self, documents_text: Dict[str, str], decision_context: str, criteria: List[str] = None) -> Dict:
        """
        Generate decision recommendations based on documents.
        """
        try:
            criteria_text = ""
            if criteria:
                criteria_text = f"\nDecision Criteria:\n" + "\n".join(f"- {c}" for c in criteria)

            combined_text = " ".join(documents_text.values())
            
            prompt = f"""
Based on the following documents and context, provide decision recommendations.

Decision Context: {decision_context}
{criteria_text}

Documents:
{combined_text}

Provide:
1. Top 3 recommendations
2. Pros and cons for each
3. Risk assessment
4. Supporting evidence from the documents
"""

            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert business analyst providing strategic recommendations."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=2000
            )

            recommendations_text = response.choices[0].message.content
            
            return {
                "recommendations": recommendations_text,
                "decision_context": decision_context,
                "criteria_used": criteria or []
            }

        except Exception as e:
            logger.error(f"Error generating recommendations: {str(e)}")
            raise

    async def generate_executive_summary(self, documents_text: Dict[str, str], focus_areas: List[str] = None) -> Dict:
        """
        Generate comprehensive executive summary.
        """
        try:
            focus_instruction = ""
            if focus_areas:
                focus_instruction = f"\nFocus Areas: {', '.join(focus_areas)}"

            combined_text = " ".join(documents_text.values())
            
            prompt = f"""
Create a comprehensive executive summary of the following documents.{focus_instruction}

Documents:
{combined_text}

Include:
1. Overview (2-3 sentences)
2. Key Findings (3-5 bullet points)
3. Critical Issues (if any)
4. Recommendations (2-3 action items)
5. Next Steps
"""

            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert executive summary writer."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.5,
                max_tokens=2000
            )

            summary = response.choices[0].message.content
            
            return {
                "executive_summary": summary,
                "generated_at": str(datetime.now()),
                "document_count": len(documents_text),
                "focus_areas": focus_areas or []
            }

        except Exception as e:
            logger.error(f"Error generating executive summary: {str(e)}")
            raise

    async def extract_key_information(self, text: str) -> Dict:
        """
        Extract key information from text.
        """
        try:
            prompt = f"""
Extract key information from the following text:

{text}

Identify:
1. Main topics
2. Key entities (people, organizations, locations)
3. Important dates and numbers
4. Critical action items
5. Risks or concerns
"""

            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert information extraction specialist."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.5,
                max_tokens=1500
            )

            return {"extracted_information": response.choices[0].message.content}

        except Exception as e:
            logger.error(f"Error extracting information: {str(e)}")
            raise

from datetime import datetime
