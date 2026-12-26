# Sprint_6 — UI-тесты Яндекс.Самокат

Проект: Python + Selenium + Pytest + Allure, Page Object Model.

## Установка

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

## Запуск

```bash
pytest
```

Результаты Allure:

```bash
pytest --alluredir=allure-results
allure serve allure-results
```

Для команды `allure serve` отдельно установи Allure Commandline:
https://allurereport.org/docs/install/

## Важно

Локаторы и тексты интерфейса учебного сайта могут меняться. Если элемент не находится,
проверь его в Firefox DevTools (F12 → Inspector) и обнови локатор в соответствующем
Page Object. Тесты заказа используют обычные позитивные данные; даты и доступность
станций зависят от состояния учебного сервиса.
