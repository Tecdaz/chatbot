# Mercado Libre recommendation chatbot

Product recommendation chatbot for Mercado Libre, built with **Rasa** and deployed on Telegram. A Python scraper (`scripts/scraper.py`) collects Mercado Libre categories and builds the product dataset (`data/productos.csv`) the bot uses to recommend products by category, brand, color, size and price. Includes a Prolog knowledge base (`prolog/`) developed for the Programación Exploratoria course at UNICEN (2023).

**Stack:** Python · Rasa · requests · lxml · Prolog

## Run locally

```bash
pip install -r requirements.txt
rasa train
rasa run actions &
rasa shell
```

---

Chatbot de recomendación de productos de Mercado Libre para la materia Programación Exploratoria (UNICEN).
