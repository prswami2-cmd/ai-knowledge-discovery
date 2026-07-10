import logging
from typing import Optional
from app.core.config import settings

logger = logging.getLogger(__name__)

class DocumentValidator:
    """
    Validate documents during upload and processing.
    """
    
    @staticmethod
    def validate_filename(filename: str) -> bool:
        """
        Validate filename format.
        """
        if not filename or len(filename) == 0:
            return False
        
        ext = filename.split(".")[-1].lower()
        return ext in settings.ALLOWED_FILE_TYPES
    
    @staticmethod
    def validate_file_size(file_size: int) -> bool:
        """
        Validate file size is within limits.
        """
        max_size_bytes = settings.MAX_UPLOAD_SIZE_MB * 1024 * 1024
        return 0 < file_size <= max_size_bytes
    
    @staticmethod
    def validate_text_content(text: str, min_length: int = 10) -> bool:
        """
        Validate extracted text content.
        """
        if not text or len(text.strip()) < min_length:
            return False
        return True
    
    @staticmethod
    def validate_chunk(chunk: str, min_length: int = 5) -> bool:
        """
        Validate individual chunk.
        """
        return len(chunk.strip()) >= min_length
    
    @staticmethod
    def validate_embedding(embedding: list, expected_dim: int = 1536) -> bool:
        """
        Validate embedding vector.
        """
        if not isinstance(embedding, list):
            return False
        if len(embedding) != expected_dim:
            return False
        return all(isinstance(x, (int, float)) for x in embedding)

class SearchValidator:
    """
    Validate search queries and parameters.
    """
    
    @staticmethod
    def validate_search_query(query: str, min_length: int = 2, max_length: int = 1000) -> bool:
        """
        Validate search query.
        """
        if not query or not isinstance(query, str):
            return False
        
        query_len = len(query.strip())
        return min_length <= query_len <= max_length
    
    @staticmethod
    def validate_top_k(top_k: int, min_k: int = 1, max_k: int = 100) -> bool:
        """
        Validate top_k parameter.
        """
        return min_k <= top_k <= max_k
    
    @staticmethod
    def validate_document_ids(document_ids: list) -> bool:
        """
        Validate document IDs list.
        """
        if not isinstance(document_ids, list):
            return False
        if len(document_ids) == 0:
            return False
        return all(isinstance(doc_id, str) for doc_id in document_ids)

class AnalysisValidator:
    """
    Validate analysis requests.
    """
    
    @staticmethod
    def validate_analysis_type(analysis_type: str) -> bool:
        """
        Validate analysis type.
        """
        valid_types = ["conflict", "summary", "recommendation", "executive_summary"]
        return analysis_type in valid_types
    
    @staticmethod
    def validate_summary_type(summary_type: str) -> bool:
        """
        Validate summary type.
        """
        valid_types = ["brief", "detailed", "executive"]
        return summary_type in valid_types
    
    @staticmethod
    def validate_decision_context(context: str, min_length: int = 10) -> bool:
        """
        Validate decision context.
        """
        if not context or not isinstance(context, str):
            return False
        return len(context.strip()) >= min_length

class BatchValidator:
    """
    Validate batch operations.
    """
    
    @staticmethod
    def validate_batch_size(size: int, max_size: int = 100) -> bool:
        """
        Validate batch size.
        """
        return 1 <= size <= max_size
    
    @staticmethod
    def validate_pagination_params(skip: int, limit: int, max_limit: int = 100) -> bool:
        """
        Validate pagination parameters.
        """
        if skip < 0 or limit < 1:
            return False
        return limit <= max_limit
