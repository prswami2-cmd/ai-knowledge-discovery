import logging
from typing import List, Tuple
import re

logger = logging.getLogger(__name__)

class DocumentProcessor:
    def __init__(self):
        self.supported_types = ["pdf", "docx", "txt", "pptx"]

    def extract_text(self, file_path: str, file_type: str) -> str:
        """
        Extract text from different document types.
        """
        try:
            file_type = file_type.lower()
            
            if file_type == "pdf":
                return self._extract_from_pdf(file_path)
            elif file_type == "docx":
                return self._extract_from_docx(file_path)
            elif file_type == "txt":
                return self._extract_from_txt(file_path)
            elif file_type == "pptx":
                return self._extract_from_pptx(file_path)
            else:
                raise ValueError(f"Unsupported file type: {file_type}")
        except Exception as e:
            logger.error(f"Error extracting text from {file_path}: {str(e)}")
            raise

    def _extract_from_pdf(self, file_path: str) -> str:
        """
        Extract text from PDF file.
        """
        try:
            from PyPDF2 import PdfReader
            text = ""
            with open(file_path, "rb") as file:
                pdf_reader = PdfReader(file)
                for page in pdf_reader.pages:
                    text += page.extract_text()
            return text
        except Exception as e:
            logger.error(f"Error extracting PDF: {str(e)}")
            raise

    def _extract_from_docx(self, file_path: str) -> str:
        """
        Extract text from DOCX file.
        """
        try:
            from docx import Document
            text = ""
            doc = Document(file_path)
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            for table in doc.tables:
                for row in table.rows:
                    for cell in row.cells:
                        text += cell.text + " "
                    text += "\n"
            return text
        except Exception as e:
            logger.error(f"Error extracting DOCX: {str(e)}")
            raise

    def _extract_from_txt(self, file_path: str) -> str:
        """
        Extract text from TXT file.
        """
        try:
            with open(file_path, "r", encoding="utf-8") as file:
                return file.read()
        except Exception as e:
            logger.error(f"Error extracting TXT: {str(e)}")
            raise

    def _extract_from_pptx(self, file_path: str) -> str:
        """
        Extract text from PPTX file.
        """
        try:
            from pptx import Presentation
            text = ""
            prs = Presentation(file_path)
            for slide in prs.slides:
                for shape in slide.shapes:
                    if hasattr(shape, "text"):
                        text += shape.text + "\n"
            return text
        except Exception as e:
            logger.error(f"Error extracting PPTX: {str(e)}")
            raise

    def extract_entities(self, text: str) -> List[dict]:
        """
        Extract entities (people, organizations, locations, policies) from text.
        Simple regex-based extraction. In production, use spaCy or similar NLP library.
        """
        entities = []
        
        try:
            # Simple patterns for demonstration
            # In production, use proper NER (Named Entity Recognition)
            
            # Extract email addresses
            emails = re.findall(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', text)
            for email in emails:
                entities.append({
                    "name": email,
                    "type": "EMAIL",
                    "description": f"Email address: {email}"
                })
            
            # Extract phone numbers
            phones = re.findall(r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b', text)
            for phone in phones:
                entities.append({
                    "name": phone,
                    "type": "PHONE",
                    "description": f"Phone number: {phone}"
                })
            
            # Extract dates
            dates = re.findall(r'\b\d{1,2}[-/]\d{1,2}[-/]\d{2,4}\b', text)
            for date in dates:
                entities.append({
                    "name": date,
                    "type": "DATE",
                    "description": f"Date: {date}"
                })
            
            # Extract URLs
            urls = re.findall(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\(\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', text)
            for url in urls:
                entities.append({
                    "name": url,
                    "type": "URL",
                    "description": f"Web link: {url}"
                })
            
            # Extract uppercase words (potential proper nouns)
            words = text.split()
            for i, word in enumerate(words):
                if len(word) > 3 and word.isupper() and i < len(words) - 1:
                    next_word = words[i + 1]
                    if next_word and (next_word[0].isupper() or next_word.isupper()):
                        entities.append({
                            "name": f"{word} {next_word}",
                            "type": "ORGANIZATION",
                            "description": f"Potential organization: {word} {next_word}"
                        })
            
            return entities
        except Exception as e:
            logger.error(f"Error extracting entities: {str(e)}")
            return entities

    def chunk_text(self, text: str, chunk_size: int = 1000, chunk_overlap: int = 200) -> List[str]:
        """
        Split text into overlapping chunks.
        """
        try:
            chunks = []
            text_length = len(text)
            
            if text_length <= chunk_size:
                return [text]
            
            # Split by sentences first for better semantics
            sentences = re.split(r'(?<=[.!?])\s+', text)
            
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
            
            # Add overlap if needed
            if chunk_overlap > 0 and len(chunks) > 1:
                overlapped_chunks = []
                for i, chunk in enumerate(chunks):
                    if i > 0:
                        # Add last part of previous chunk
                        prev_end = chunks[i - 1][-chunk_overlap:]
                        chunk = prev_end + " " + chunk
                    overlapped_chunks.append(chunk)
                chunks = overlapped_chunks
            
            logger.info(f"Text split into {len(chunks)} chunks")
            return chunks
        except Exception as e:
            logger.error(f"Error chunking text: {str(e)}")
            # Fallback: simple character-based chunking
            chunks = []
            for i in range(0, len(text), chunk_size - chunk_overlap):
                chunks.append(text[i:i + chunk_size])
            return chunks

    def clean_text(self, text: str) -> str:
        """
        Clean and normalize text.
        """
        try:
            # Remove extra whitespace
            text = re.sub(r'\s+', ' ', text)
            
            # Remove control characters
            text = ''.join(char for char in text if ord(char) >= 32 or char in '\n\r\t')
            
            # Normalize line breaks
            text = text.replace('\r\n', '\n')
            
            return text.strip()
        except Exception as e:
            logger.error(f"Error cleaning text: {str(e)}")
            return text

    def validate_text(self, text: str, min_length: int = 10) -> bool:
        """
        Validate if extracted text is meaningful.
        """
        return len(text.strip()) >= min_length
