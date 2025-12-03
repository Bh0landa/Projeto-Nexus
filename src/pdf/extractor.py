import fitz  # PyMuPDF
import os
from typing import Dict, Optional, Any
from utils.logger import setup_logger

logger = setup_logger("pdf_extractor")

#função para extrair texto e metadados de um PDF
def extract_text_metadata(pdf_path: str) -> Optional[Dict[str, Any]]:
    """
    Extrai texto e metadados básicos de um PDF.
    Retorna um dicionário com metadados e o texto completo.
    """
    logger.info(f"Iniciando extração de metadados do arquivo: {pdf_path}")
    try:
        doc = fitz.open(pdf_path)
        text = ""
        structure = [] # Lista de títulos/seções detectados
        
        for page_num, page in enumerate(doc):
            text += page.get_text()
            
            # Tenta detectar títulos baseados no tamanho da fonte
            blocks = page.get_text("dict")["blocks"]
            for b in blocks:
                if "lines" in b:
                    for l in b["lines"]:
                        for s in l["spans"]:
                            # Heurística simples: se a fonte for maior que 14, provavel título
                            if s["size"] > 14:
                                title_text = s["text"].strip()
                                if len(title_text) > 3: # Ignora coisas muito curtas
                                    structure.append(f"Pág {page_num+1}: {title_text}")

        metadata = {
            "num_pages": len(doc),
            "file_size": os.path.getsize(pdf_path),
            "text": text,
            "structure": structure
        }
        logger.info(f"Extração concluída com sucesso. Páginas: {len(doc)}")
        return metadata
    except Exception as e:
        logger.error(f"Erro ao ler PDF {pdf_path}: {e}")
        return None
