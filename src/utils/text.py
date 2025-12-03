from collections import Counter
import re
import string
from typing import Dict, List, Any, Set

import nltk
from nltk.corpus import stopwords

# Garante que as stopwords estão baixadas
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    print("Baixando stopwords do NLTK...")
    nltk.download('stopwords')

STOPWORDS_PT: Set[str] = set(stopwords.words('portuguese'))

def clean_text(text: str) -> str:
    """Limpa o texto removendo pontuação e convertendo para minúsculas."""
    text = text.lower()
    # Remove pontuação
    text = text.translate(str.maketrans('', '', string.punctuation))
    # Remove números soltos (opcional, mas bom para análise de palavras)
    text = re.sub(r'\b\d+\b', '', text)
    return text

def analyze_text(text: str) -> Dict[str, Any]:
    """
    Realiza análise estatística do texto.
    Retorna um dicionário com contagens e top words.
    """
    cleaned_text = clean_text(text)
    words = cleaned_text.split()
    
    # Filtra stopwords e palavras muito curtas (opcional)
    filtered_words = [w for w in words if w not in STOPWORDS_PT and len(w) > 1]
    
    word_counts = Counter(filtered_words)
    
    return {
        "total_words": len(words),
        "vocab_size": len(set(words)), # Vocabulário bruto (sem remover stopwords, mas limpo)
        "vocab_size_filtered": len(set(filtered_words)),
        "top_10_words": word_counts.most_common(10)
    }
