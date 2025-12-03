import unittest
import sys
import os

# Adiciona src ao path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from utils.text import analyze_text, clean_text

class TestTextAnalysis(unittest.TestCase):
    
    def test_clean_text(self):
        raw = "Olá, Mundo! 123."
        cleaned = clean_text(raw)
        self.assertEqual(cleaned, "olá mundo ") # assumindo que remove números e pontuação
        
    def test_analyze_text_basic(self):
        text = "gato cachorro gato pássaro"
        stats = analyze_text(text)
        
        self.assertEqual(stats['total_words'], 4)
        self.assertEqual(stats['vocab_size'], 3) # gato, cachorro, pássaro
        self.assertEqual(stats['top_10_words'][0][0], 'gato')
        self.assertEqual(stats['top_10_words'][0][1], 2)

    def test_stopwords(self):
        # "de" e "o" devem ser removidos
        text = "o gato de botas"
        stats = analyze_text(text)
        
        # Apenas "gato" e "botas" devem contar para o top words/vocab filtrado
        # Depende da implementação exata do analyze_text, mas vamos verificar se "de" não está no top
        top_words = [w[0] for w in stats['top_10_words']]
        self.assertNotIn('de', top_words)
        self.assertNotIn('o', top_words)

if __name__ == '__main__':
    unittest.main()
