# agents/agent_1_ingestion.py
import uuid
import os
import logging
from pathlib import Path
from datetime import datetime

import fitz  # PyMuPDF
from PIL import Image
import docx

logger = logging.getLogger(__name__)

ALLOWED_TYPES = {
    "application/pdf": "pdf",
    "image/jpeg": "image",
    "image/png": "image",
    "text/plain": "text",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document": "docx"
}

MAX_FILE_SIZE_MB = 10


def ingest_document(file_path: str, filename: str, content_type: str) -> dict:
    """
    Agent 1: Recibe, valida y normaliza documentos.
    Input:  file_path, filename, content_type
    Output: document_id, file_type, metadata
    """
    start = datetime.now()
    logger.info(f"Agent 1 START: {filename}")

    # Validar tipo
    if content_type not in ALLOWED_TYPES:
        raise ValueError(f"Tipo no soportado: {content_type}")

    file_type = ALLOWED_TYPES[content_type]

    # Validar tamaño
    size_mb = os.path.getsize(file_path) / (1024 * 1024)
    if size_mb > MAX_FILE_SIZE_MB:
        raise ValueError(f"Archivo muy grande: {size_mb:.1f}MB (max {MAX_FILE_SIZE_MB}MB)")

    # Generar ID único
    document_id = str(uuid.uuid4())

    # Extraer metadata según tipo
    metadata = _extract_metadata(file_path, file_type)

    duration = (datetime.now() - start).total_seconds() * 1000
    logger.info(f"Agent 1 END: {filename} - {duration:.0f}ms")

    return {
        "document_id": document_id,
        "filename": filename,
        "file_path": file_path,
        "file_type": file_type,
        "file_size_mb": round(size_mb, 2),
        "page_count": metadata.get("page_count", 1),
        "status": "ingested",
        "timestamp": datetime.now().isoformat(),
        "processing_time_ms": int(duration)
    }


def _extract_metadata(file_path: str, file_type: str) -> dict:
    """Extrae metadata según tipo de archivo."""
    if file_type == "pdf":
        doc = fitz.open(file_path)
        return {"page_count": len(doc)}

    elif file_type == "image":
        img = Image.open(file_path)
        return {"page_count": 1, "dimensions": img.size}

    elif file_type == "docx":
        doc = docx.Document(file_path)
        return {"page_count": len(doc.paragraphs)}

    elif file_type == "text":
        return {"page_count": 1}

    return {}