import unittest
import sys
import os
import fitz

# Adiciona src ao path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from pdf.extractor import extract_text_metadata

class TestPDFExtractor(unittest.TestCase):
    
    def setUp(self):
        # Cria um PDF temporário para teste
        self.test_pdf = "temp_test.pdf"
        doc = fitz.open()
        page = doc.new_page()
        page.insert_text((50, 50), "Teste de unidade PDF.\nLinha 2.", fontsize=12)
        doc.save(self.test_pdf)
        doc.close()

    def tearDown(self):
        # Remove o PDF temporário
        if os.path.exists(self.test_pdf):
            os.remove(self.test_pdf)

    def test_extract_metadata(self):
        data = extract_text_metadata(self.test_pdf)
        
        self.assertIsNotNone(data)
        self.assertEqual(data['num_pages'], 1)
        self.assertIn("Teste de unidade PDF", data['text'])
        self.assertGreater(data['file_size'], 0)

    def test_invalid_pdf(self):
        data = extract_text_metadata("arquivo_inexistente.pdf")
        self.assertIsNone(data)

if __name__ == '__main__':
    unittest.main()
