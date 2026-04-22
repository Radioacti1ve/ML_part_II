# Ollama LLM Inference Project

## Описание
Проект демонстрирует работу с локальной LLM через Ollama API.

## Стек
- Ollama
- Qwen2.5:0.5B
- Python (requests)

## Как запустить

1. Установить Ollama - `https://ollama.com/download`
2. Скачать модель:
   `ollama pull qwen2.5:0.5b`

3. Запустить сервер:
  `ollama serve`

4. Установить зависимости:
   `pip install -r requirements.txt`

5. Запустить скрипт:
   `python src/client.py`

## Результат
Результаты сохраняются в `data/report.csv`

## Пример результата

Ниже приведён пример ответа модели (полный список — в `data/report.csv`):

**Запрос:**
Назови 3 столицы Европы

**Ответ:**
1.Рим (Римская империя)  2.Лондон  3.Милан