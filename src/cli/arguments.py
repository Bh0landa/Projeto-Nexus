import argparse

def parse_arguments():
    """
    Configura e faz o parse dos argumentos da linha de comando.
    """
    parser = argparse.ArgumentParser(description="Nexus PDF Tool - Análise e Resumo de PDFs com IA Local")
    
    parser.add_argument("pdf_path", help="Caminho para o arquivo PDF.")
    parser.add_argument("-o", "--output", default="output", help="Diretório de saída para imagens e relatórios.")
    parser.add_argument("--model", default="Qwen/Qwen2.5-1.5B-Instruct", help="Modelo Hugging Face a ser usado.")
    parser.add_argument("--no-images", action="store_true", help="Pular extração de imagens.")
    parser.add_argument("--no-llm", action="store_true", help="Pular geração de resumo com IA.")
    
    return parser.parse_args()
