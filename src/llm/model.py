from transformers import pipeline, Pipeline
import torch
from typing import Optional
from utils.logger import setup_logger

logger = setup_logger("llm_loader")

def load_model(model_name: str = "Qwen/Qwen2.5-1.5B-Instruct") -> Optional[Pipeline]:
    """
    Carrega o modelo LLM local usando Hugging Face pipeline.
    Retorna o pipeline de geração de texto.
    """
    logger.info(f"Carregando modelo {model_name}... (isso pode demorar na primeira vez)")
    try:
        # Verifica se há GPU disponível
        device = 0 if torch.cuda.is_available() else -1
        logger.info(f"Usando dispositivo: {'GPU' if device == 0 else 'CPU'}")
        
        # Carrega o pipeline
        # Usamos device_map="auto" se possível, ou device manual
        if device == 0:
            pipe = pipeline("text-generation", model=model_name, device_map="auto", torch_dtype=torch.float16)
        else:
            pipe = pipeline("text-generation", model=model_name, device=-1) # CPU
            
        logger.info("Modelo carregado com sucesso.")
        return pipe
    except Exception as e:
        logger.error(f"Erro ao carregar modelo: {e}")
        return None
