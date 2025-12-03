import fitz
import os
from utils.logger import setup_logger

logger = setup_logger("image_extractor")

def extract_images(pdf_path: str, output_dir: str) -> int:
    """
    Extrai imagens de um PDF e salva no diretório especificado.
    Retorna o número de imagens extraídas.
    """
    logger.info(f"Iniciando extração de imagens de: {pdf_path}")
    try:
        doc = fitz.open(pdf_path)
        
        # Cria diretório específico para o PDF
        pdf_name = os.path.splitext(os.path.basename(pdf_path))[0]
        save_dir = os.path.join(output_dir, pdf_name)
        os.makedirs(save_dir, exist_ok=True)
        
        count = 0
        for page_index, page in enumerate(doc):
            image_list = page.get_images()
            
            for image_index, img in enumerate(image_list):
                try:
                    xref = img[0]
                    pix = fitz.Pixmap(doc, xref)
                    
                    if pix.n - pix.alpha < 4:       # this is GRAY or RGB
                        pix.save(f"{save_dir}/page_{page_index+1}_img_{image_index+1}.png")
                    else:               # CMYK: convert to RGB first
                        pix1 = fitz.Pixmap(fitz.csRGB, pix)
                        pix1.save(f"{save_dir}/page_{page_index+1}_img_{image_index+1}.png")
                        pix1 = None
                    pix = None
                    count += 1
                except Exception as img_err:
                    logger.warning(f"Falha ao extrair imagem {image_index} da página {page_index}: {img_err}")
                
        logger.info(f"Total de imagens extraídas: {count}")
        return count
    except Exception as e:
        logger.error(f"Erro fatal ao extrair imagens: {e}")
        return 0
