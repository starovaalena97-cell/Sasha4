"""Функции для маскировки номеров карт и счетов."""


def get_mask_card_number(card_number: str) -> str:
    """
    Маскирует номер карты.
    Пример: "1234567890123456" -> "1234 56** **** 3456"
    """
    if not card_number:
        return ""
    if len(card_number) < 6:
        raise ValueError("Номер карты слишком короткий")

    # Первые 4 цифры
    first_part = card_number[:4]
    # Следующие 2 цифры
    second_part = card_number[4:6]
    # Последние 4 цифры
    last_part = card_number[-4:]

    return f"{first_part} {second_part}** **** {last_part}"


def get_mask_account(account_number: str) -> str:
    """
    Маскирует номер счета.
    Пример: "12345678901234567890" -> "**7890"
    """
    if not account_number:
        return ""
    if len(account_number) < 4:
        raise ValueError("Номер счета слишком короткий")

    # Показываем только последние 4 цифры
    return f"**{account_number[-4:]}"