# Тестовое задание: Telegram - Краткая инструкция по запуску

## Установка (через Poetry)

```bash
git clone
cd Mini-integration_with_Telegram
poetry install
poetry env activate
Вывод предыдущей команды
```
## Инструкция по заруску

1. Создай бота через @BotFather → получи токен
2. Узнай свой chat_id:
    - Напиши боту @userinfobot → он пришлёт твой личный ID
    или
    - Добавь бота в любой чат/группу и перейди по ссылке:
    https://api.telegram.org/bot{token}:getUpdates
3. Создай файл file.txt с нужным текстом
Отправь:
```bash
telegram_sender.py TOKEN_CHAT_BOT CHAT_ID file.txt
```
Если всё успешно:
В консоли: Сообщение отправлено успешно!
