"""Функции для фильтрации и сортировки транзакций."""

from typing import List, Dict


def filter_by_state(transactions: List[Dict], state: str = "EXECUTED") -> List[Dict]:
    """
    Фильтрует список транзакций по статусу.
    Если статус не указан, фильтрует по "EXECUTED".
    """
    if not transactions:
        return []

    # Оставляем только транзакции с нужным статусом
    return [t for t in transactions if t.get("state") == state]


def sort_by_date(transactions: List[Dict], reverse: bool = True) -> List[Dict]:
    """
    Сортирует транзакции по дате.
    reverse=True - сначала новые, reverse=False - сначала старые.
    """
    if not transactions:
        return []

    # Сортируем по ключу "date"
    return sorted(transactions, key=lambda x: x["date"], reverse=reverse)