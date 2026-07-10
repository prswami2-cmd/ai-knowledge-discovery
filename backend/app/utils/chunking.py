import logging
from typing import List

logger = logging.getLogger(__name__)

class ChunkingStrategy:
    """
    Base class for chunking strategies.
    """
    def chunk(self, text: str, chunk_size: int, overlap: int) -> List[str]:
        raise NotImplementedError

class SentenceChunking(ChunkingStrategy):
    """
    Chunk text by sentences for semantic coherence.
    """
    def chunk(self, text: str, chunk_size: int, overlap: int) -> List[str]:
        import re
        sentences = re.split(r'(?<=[.!?])\s+', text)
        chunks = []
        current_chunk = ""
        
        for sentence in sentences:
            if len(current_chunk) + len(sentence) < chunk_size:
                current_chunk += " " + sentence
            else:
                if current_chunk:
                    chunks.append(current_chunk.strip())
                current_chunk = sentence
        
        if current_chunk:
            chunks.append(current_chunk.strip())
        
        return chunks

class ParagraphChunking(ChunkingStrategy):
    """
    Chunk text by paragraphs.
    """
    def chunk(self, text: str, chunk_size: int, overlap: int) -> List[str]:
        paragraphs = text.split('\n\n')
        chunks = []
        current_chunk = ""
        
        for para in paragraphs:
            if len(current_chunk) + len(para) < chunk_size:
                current_chunk += "\n\n" + para
            else:
                if current_chunk:
                    chunks.append(current_chunk.strip())
                current_chunk = para
        
        if current_chunk:
            chunks.append(current_chunk.strip())
        
        return chunks

class CharacterChunking(ChunkingStrategy):
    """
    Simple character-based chunking with overlap.
    """
    def chunk(self, text: str, chunk_size: int, overlap: int) -> List[str]:
        chunks = []
        for i in range(0, len(text), chunk_size - overlap):
            chunks.append(text[i:i + chunk_size])
        return chunks

def get_chunking_strategy(strategy_name: str = "sentence") -> ChunkingStrategy:
    """
    Factory function to get chunking strategy.
    """
    strategies = {
        "sentence": SentenceChunking(),
        "paragraph": ParagraphChunking(),
        "character": CharacterChunking()
    }
    return strategies.get(strategy_name, SentenceChunking())
