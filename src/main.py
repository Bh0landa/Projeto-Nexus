import sys
import os
import time

# Adiciona o diretório src ao path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from cli.arguments import parse_arguments
from pdf.extractor import extract_text_metadata
from pdf.images import extract_images
from utils.text import analyze_text
from llm.model import load_model
from llm.summarize import generate_summary
from utils.logger import setup_logger
from utils.report import generate_markdown_report

logger = setup_logger("main")

def main():
    args = parse_arguments()
    
    print(f"--- Nexus PDF Tool ---")
    print(f"Analisando: {args.pdf_path}")
    
    # 1. Extração de Metadados e Texto
    metadata = extract_text_metadata(args.pdf_path)
    if not metadata:
        logger.error("Falha ao processar PDF. Encerrando.")
        return

    # 2. Análise de Texto
    text_stats = analyze_text(metadata['text'])
    
    # 3. Extração de Imagens
    num_images = 0
    if not args.no_images:
        print("Extraindo imagens...")
        num_images = extract_images(args.pdf_path, args.output)
    
    # 4. Resumo com LLM
    summary = "Resumo ignorado (--no-llm)."
    if not args.no_llm:
        print("Iniciando IA (pode demorar)...")
        pipe = load_model(args.model)
        if pipe:
            summary = generate_summary(pipe, metadata['text'])
        else:
            summary = "Erro ao carregar modelo."
            
    # 5. Gerar Relatório
    report_data = {
        "filename": os.path.basename(args.pdf_path),
        "num_pages": metadata['num_pages'],
        "file_size": metadata['file_size'],
        "text_stats": text_stats,
        "num_images": num_images,
        "structure": metadata.get('structure', []),
        "summary": summary
    }
    
    report_path = os.path.join(args.output, f"relatorio_{os.path.basename(args.pdf_path)}.md")
    os.makedirs(args.output, exist_ok=True)
    generate_markdown_report(report_data, report_path)
    
    print(f"\n--- Concluído! ---")
    print(f"Relatório salvo em: {report_path}")
    if num_images > 0:
        print(f"Imagens salvas em: {args.output}/{os.path.splitext(os.path.basename(args.pdf_path))[0]}")

if __name__ == "__main__":
    main()
