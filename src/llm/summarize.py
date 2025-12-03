from transformers import Pipeline
from typing import Union
from utils.logger import setup_logger

logger = setup_logger("summarizer")

def generate_summary(pipe: Pipeline, text: str, max_length: int = 500) -> str:
    """
    Gera um resumo do texto usando o modelo carregado.
    """
    if not pipe:
        logger.error("Tentativa de gerar resumo sem modelo carregado.")
        return "Modelo não carregado."

    # Truncar texto se for muito longo para o prompt (limite simples)
    # Modelos pequenos tem contexto limitado (ex: 2048 ou 4096 tokens)
    # Vamos pegar os primeiros 3000 caracteres como uma aproximação segura para teste
    truncated_text = text[:3000]
    
    prompt = f"""
    Abaixo está o texto extraído de um documento PDF. Por favor, faça um resumo conciso e informativo, em português, destacando os pontos principais.

    Texto:
    {truncated_text}

    Resumo:
    """

    try:
        logger.info("Enviando texto para o modelo...")
        outputs = pipe(
            prompt, 
            max_new_tokens=max_length, 
            do_sample=True, 
            temperature=0.7, 
            top_k=50, 
            top_p=0.95
        )
        
        # Extrai apenas o texto gerado (remove o prompt)
        generated_text = outputs[0]['generated_text']
        # Tenta limpar o prompt da saída se o modelo repetir
        if prompt in generated_text:
            summary = generated_text.replace(prompt, "").strip()
        else:
            # Fallback simples, pega tudo após "Resumo:" se existir
            if "Resumo:" in generated_text:
                summary = generated_text.split("Resumo:")[-1].strip()
            else:
                summary = generated_text
        
        logger.info("Resumo gerado com sucesso.")
        return summary
    except Exception as e:
        logger.error(f"Erro na geração do resumo: {e}")
        return f"Erro na geração do resumo: {e}"
