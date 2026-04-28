"""Функции для маскировки и форматирования дат."""

from src.masks import get_mask_card_number, get_mask_account


def mask_account_card(account_or_card: str) -> str:
    """
    Определяет тип (карта или счет) и маскирует номер.
    Пример: "Visa 1234567890123456" -> "Visa 1234 56** **** 3456"
    """
    # Отделяем тип от номера (последняя часть строки)
    parts = account_or_card.rsplit(maxsplit=1)
    if len(parts) != 2:
        raise ValueError("Не удалось определить тип и номер")

    card_type, number = parts

    # Проверяем, что номер состоит только из цифр
    if not number or not number.isdigit():
        raise ValueError("Не удалось определить тип и номер")

    if len(number) < 4:
        raise ValueError("Не удалось определить тип и номер")

    # Если тип "счет" - маскируем как счет, иначе как карту
    if card_type.lower() == "счёт":
        masked_number = get_mask_account(number)
    else:
        masked_number = get_mask_card_number(number)

    return f"{card_type} {masked_number}"


def get_date(date_string: str) -> str:
    """
    Преобразует дату из формата ISO в формат ДД.ММ.ГГГГ.
    Пример: "2024-03-15T10:30:00" -> "15.03.2024"
    """
    if not date_string:
        raise ValueError("Пустая строка даты")

    try:
        # Берем только часть до T (дату)
        date_part = date_string.split("T")[0]
        year, month, day = date_part.split("-")
        return f"{day}.{month}.{year}"
    except (IndexError, ValueError):
        raise ValueError("Неверный формат даты")