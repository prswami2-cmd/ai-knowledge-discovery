import logging
import numpy as np
from typing import List
from app.core.config import settings

logger = logging.getLogger(__name__)

class EmbeddingService:
    def __init__(self):
        try:
            from openai import OpenAI
            self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
            self.model = settings.OPENAI_EMBEDDING_MODEL
        except Exception as e:
            logger.error(f"Error initializing OpenAI client: {str(e)}")
            raise

    async def embed_text(self, text: str) -> List[float]:
        """
        Generate embedding for text using OpenAI.
        """
        try:
            # Remove newlines and extra spaces
            text_clean = " ".join(text.split())
            
            # Truncate to max tokens (roughly 8000 tokens = 32000 chars)
            max_chars = 32000
            if len(text_clean) > max_chars:
                text_clean = text_clean[:max_chars]

            response = self.client.embeddings.create(
                input=text_clean,
                model=self.model
            )
            
            embedding = response.data[0].embedding
            return embedding

        except Exception as e:
            logger.error(f"Error generating embedding: {str(e)}")
            raise

    async def embed_texts(self, texts: List[str]) -> List[List[float]]:
        """
        Generate embeddings for multiple texts.
        """
        embeddings = []
        for text in texts:
            embedding = await self.embed_text(text)
            embeddings.append(embedding)
        return embeddings

    def similarity(self, embedding1: List[float], embedding2: List[float]) -> float:
        """
        Calculate cosine similarity between two embeddings.
        """
        try:
            vec1 = np.array(embedding1)
            vec2 = np.array(embedding2)
            
            dot_product = np.dot(vec1, vec2)
            norm1 = np.linalg.norm(vec1)
            norm2 = np.linalg.norm(vec2)
            
            similarity = dot_product / (norm1 * norm2)
            return float(similarity)
        except Exception as e:
            logger.error(f"Error calculating similarity: {str(e)}")
            return 0.0

    def batch_similarity(self, embedding: List[float], embeddings: List[List[float]]) -> List[float]:
        """
        Calculate similarity between one embedding and multiple embeddings.
        """
        similarities = []
        for emb in embeddings:
            sim = self.similarity(embedding, emb)
            similarities.append(sim)
        return similarities
