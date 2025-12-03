import logging
import os
import sys

def setup_logger(name: str = "nexus_logger", log_file: str = "nexus.log", level: int = logging.INFO) -> logging.Logger:
    """
    Configura e retorna um logger que escreve no console e em arquivo.
    """
    # Formato do log
    formatter = logging.Formatter(
        fmt='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )

    # Handler de Arquivo
    file_handler = logging.FileHandler(log_file, encoding='utf-8')
    file_handler.setFormatter(formatter)

    # Handler de Console (Stdout)
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)

    # Configuração do Logger
    logger = logging.getLogger(name)
    logger.setLevel(level)
    
    # Evita duplicidade de handlers se a função for chamada mais de uma vez
    if not logger.handlers:
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    return logger
