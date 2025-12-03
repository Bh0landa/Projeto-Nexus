# Nexus PDF Tool 🚀

Ferramenta CLI em Python para análise, extração de imagens e resumo de PDFs usando Inteligência Artificial local.

## Funcionalidades

- **Análise Estatística**: Contagem de palavras, vocabulário e top words.
- **Extração de Imagens**: Salva todas as imagens do PDF.
- **Resumo com IA**: Usa LLM local (Qwen 2.5) para resumir o conteúdo.
- **Relatórios**: Gera relatórios detalhados em Markdown.
- **Estrutura**: Detecção básica de títulos e seções.

## Instalação

1. Clone o repositório.
2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

## Uso

```bash
python src/main.py seu_arquivo.pdf
```

### Opções
- `--output`: Pasta de saída (padrão: `output`).
- `--no-images`: Não extrair imagens.
- `--no-llm`: Não gerar resumo.
- `--model`: Especificar outro modelo Hugging Face.

## Testes

Para rodar os testes unitários:
```bash
python -m unittest discover tests
```

## Estrutura

- `src/`: Código fonte modular.
- `tests/`: Testes unitários.
