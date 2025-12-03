from typing import Dict, Any, List
import os
from utils.logger import setup_logger

logger = setup_logger("report_generator")

def generate_markdown_report(data: Dict[str, Any], output_path: str = "relatorio_final.md"):
    """
    Gera um relatório unificado em Markdown com todas as análises.
    """
    logger.info(f"Gerando relatório final em: {output_path}")
    
    try:
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(f"# Relatório de Análise: {data.get('filename', 'Documento')}\n\n")
            
            # Seção 1: Metadados
            f.write("## 1. Informações Gerais\n")
            f.write(f"- **Páginas**: {data.get('num_pages')}\n")
            f.write(f"- **Tamanho**: {data.get('file_size')} bytes\n")
            f.write(f"- **Imagens Extraídas**: {data.get('num_images')}\n\n")
            
            # Seção 2: Estrutura Detectada
            structure = data.get('structure', [])
            if structure:
                f.write("## 2. Estrutura Detectada (Prováveis Títulos)\n")
                for item in structure:
                    f.write(f"- {item}\n")
                f.write("\n")
            
            # Seção 3: Estatísticas de Texto
            stats = data.get('text_stats', {})
            f.write("## 3. Análise Textual\n")
            f.write(f"- **Total de Palavras**: {stats.get('total_words')}\n")
            f.write(f"- **Vocabulário Único**: {stats.get('vocab_size')}\n")
            f.write("### Top 10 Palavras Mais Comuns\n")
            for word, count in stats.get('top_10_words', []):
                f.write(f"- **{word}**: {count}\n")
            f.write("\n")
            
            # Seção 4: Resumo IA
            f.write("## 4. Resumo Gerado por IA\n")
            f.write(f"> {data.get('summary', 'Resumo não disponível.')}\n")
            
        logger.info("Relatório gerado com sucesso.")
        return True
    except Exception as e:
        logger.error(f"Erro ao gerar relatório: {e}")
        return False
