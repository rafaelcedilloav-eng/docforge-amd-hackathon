# tests/test_agent1.py
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.agent_1_ingestion import ingest_document

# Crear archivo de prueba
test_file = "tests/test_document.txt"
with open(test_file, "w") as f:
    f.write("Este es un documento de prueba para DocForge.\nContiene texto simple para validar Agent 1.")

# Ejecutar Agent 1
result = ingest_document(
    file_path=test_file,
    filename="test_document.txt",
    content_type="text/plain"
)

print("Agent 1 funcionando OK")
print(f"   document_id: {result['document_id']}")
print(f"   file_type:   {result['file_type']}")
print(f"   status:      {result['status']}")
print(f"   tiempo:      {result['processing_time_ms']}ms")