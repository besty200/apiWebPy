from flask import Flask, render_template
import requests

app = Flask(__name__)

QUOTE_API_URL = "https://zenquotes.io/api/random"


def get_random_quote():
    """Получает случайную цитату из публичного API."""
    try:
        response = requests.get(QUOTE_API_URL, timeout=5)
        response.raise_for_status()
        data = response.json()

        # ZenQuotes возвращает список с одним объектом:
        # [{"q": "Текст цитаты", "a": "Автор"}]
        if isinstance(data, list) and data:
            return {
                "text": data[0].get("q", "Цитата не найдена"),
                "author": data[0].get("a", "Неизвестный автор")
            }

    except requests.RequestException:
        pass

    return {
        "text": "Не удалось получить цитату. Проверьте подключение к интернету.",
        "author": "Система"
    }


@app.route("/")
def index():
    quote = get_random_quote()
    return render_template("index.html", quote=quote)


if __name__ == "__main__":
    app.run(debug=True)
