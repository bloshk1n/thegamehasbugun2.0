from flask import Flask, request, send_from_directory
import requests
import os
import user_agents

app = Flask(__name__, static_folder='public')

# Telegram config
TELEGRAM_TOKEN = '7939212952:AAEeVct5x4UPXxfWRuH4fAzPix8IZ4PwGqU'
CHAT_ID = '5279816064'

@app.route('/')
def index():
    ip = request.headers.get('X-Forwarded-For', request.remote_addr)
    ua_string = request.headers.get('User-Agent')
    ua = user_agents.parse(ua_string)

    # Геолокация по IP (через ipapi.co)
    try:
        geo = requests.get(f'https://ipapi.co/{ip}/json/').json()
        country = geo.get('country_name', 'неизвестно')
    except:
        country = 'неизвестно'

    # Формируем сообщение
    message = f"""
🕹️ Новый переход на сайт!
🌍 IP: {ip}
📍 Страна: {country}
📱 Устройство: {ua.os.family} - {ua.browser.family}
🧠 Агент: {ua_string}
"""

    # Отправка в Telegram
    try:
        requests.post(f'https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage', data={
            'chat_id': CHAT_ID,
            'text': message
        })
    except Exception as e:
        print(f'Ошибка при отправке Telegram-сообщения: {e}')

    return send_from_directory('public', 'index.html')

# Статика (CSS и т.п.)
@app.route('/<path:path>')
def static_files(path):
    return send_from_directory('public', path)

if __name__ == '__main__':
    app.run(debug=True)
