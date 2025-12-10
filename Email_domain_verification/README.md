# Тестовое задание: Email - Краткая инструкция по запуску

## Установка (через Poetry)

```bash
git clone
cd Email_domain_verification
poetry install
poetry env activate
Вывод предыдущей команды
```
## Пример заруска модуля
```bash
email_checker.py user@gmail.com test@nosuchdomain12345.xyz mail@yandex.ru
```

## Пример вывода:
```bash
textuser@gmail.com: Домен валиден
test@nosuchdomain12345.xyz: Домен отсутствует
mail@yandex.ru: Домен валиден
```
