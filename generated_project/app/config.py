import os

# API key for GROQ, read from environment variable
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Default models for summarization and embedding
DEFAULT_SUMMARY_MODEL = "gpt-3.5-turbo"
DEFAULT_EMBEDDING_MODEL = "text-embedding-ada-002"

# PDF parser backend choice: either 'pdfminer' or 'pymupdf'
PDF_PARSER_BACKEND = "pdfminer"

# Maximum allowed file size in bytes (e.g., 10 MB)
MAX_FILE_SIZE = 10 * 1024 * 1024

# Allowed MIME types for uploads
ALLOWED_MIME_TYPES = [
    "application/pdf",
    "text/plain",
]

# Exported symbols
__all__ = [
    "GROQ_API_KEY",
    "DEFAULT_SUMMARY_MODEL",
    "DEFAULT_EMBEDDING_MODEL",
    "PDF_PARSER_BACKEND",
    "MAX_FILE_SIZE",
    "ALLOWED_MIME_TYPES",
]
