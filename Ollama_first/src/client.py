import requests
import csv
import os

"""
Клиент для взаимодействия с сервером Ollama LLM.
Отправляет запросы и сохраняет ответы модели в отчётный файл.
"""

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen2.5:0.5b"


def ask_ollama(prompt: str) -> str:
    """
    Отправляет запрос в сервер Ollama и возвращает сгенерированный ответ модели.

    Args:
        prompt (str): Входной текстовый запрос для LLM

    Returns:
        str: Сгенерированный ответ модели
    """
    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)
    response.raise_for_status()

    return response.json()["response"]


def run_inference(prompts: list[str]) -> list[tuple[str, str]]:
    """
    Выполняет инференс модели для списка запросов.

    Args:
        prompts (list[str]): Список входных запросов

    Returns:
        list[tuple[str, str]]: Список пар (запрос, ответ)
    """
    results = []

    for prompt in prompts:
        answer = ask_ollama(prompt)
        print(f"\nQ: {prompt}")
        print(f"A: {answer}")
        results.append((prompt, answer))

    return results



def clean_text(text: str) -> str:
    """
    Очищает текст для сохранения в CSV/Excel формат.

    Args:
        text (str): Исходный текст

    Returns:
        str: Очищенный текст без переносов строк
    """
    return text.replace("\n", " ").replace("\r", " ").strip()



def save_report(results: list[tuple[str, str]], path: str = None) -> None:
    """
    Сохраняет результаты инференса в CSV-файл с форматированием для Excel.

    Args:
        results (list[tuple[str, str]]): Список пар (запрос, ответ)
        path (str, optional): Путь к выходному файлу
    """

    base_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.abspath(os.path.join(base_dir, ".."))

    if path is None:
        path = os.path.join(project_root, "data", "report.csv")

    os.makedirs(os.path.dirname(path), exist_ok=True)

    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(
            f,
            delimiter=";",       
            quoting=csv.QUOTE_MINIMAL  
        )

        writer.writerow(["id", "query", "response"])

        for i, (q, r) in enumerate(results, 1):
            writer.writerow([
                i,
                clean_text(q),
                clean_text(r)
            ])

    print(f"[INFO] Report saved to: {path}")
    print(f"[INFO] Excel report saved to: {path}")





if __name__ == "__main__":
    prompts = [
        "Привет! Кто ты?",
        "Объясни что такое LLM",
        "Сколько будет 2+2?",
        "Что такое Python?",
        "Напиши короткий стих",
        "Объясни квантовую физику просто",
        "Что такое Ollama?",
        "Назови 3 столицы Европы",
        "Как работает интернет?",
        "Объясни машинное обучение"
    ]

    results = run_inference(prompts)
    save_report(results)