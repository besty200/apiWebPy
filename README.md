# Flask-приложение со случайными цитатами

Простое веб-приложение на Flask и Jinja.

Приложение получает случайную цитату из публичного API ZenQuotes и отображает ее на странице.

## Структура проекта

```text
flask_random_quotes_app/
├── app.py
├── requirements.txt
├── README.md
├── static/
│   └── style.css
└── templates/
    └── index.html
```

## Запуск

Установите зависимости:

```bash
pip install -r requirements.txt
```

Запустите приложение:

```bash
python app.py
```

Откройте в браузере:

```text
http://127.0.0.1:5000/
```
