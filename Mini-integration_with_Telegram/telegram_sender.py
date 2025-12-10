import requests
import sys

def send_to_telegram(bot_token, chat_id, file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            text = file.read()

        url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
        params = {
            "chat_id": chat_id,
            "text": text
        }
        response = requests.post(url, params=params)
        if response.status_code == 200:
            print("Сообщение отправлено успешно!")
        else:
            print(f"Ошибка: {response.text}")
    except Exception as e:
        print(f"Ошибка: {str(e)}")

if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Использование: python telegram_sender.py BOT_TOKEN CHAT_ID file.txt")
        sys.exit(1)

    bot_token = sys.argv[1]
    chat_id = sys.argv[2]
    file_path = sys.argv[3]
    send_to_telegram(bot_token, chat_id, file_path)
