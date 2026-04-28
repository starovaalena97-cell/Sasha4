import pytest
from src.masks import get_mask_card_number, get_mask_account

class TestGetMaskCardNumber:
    """Тесты для маскирования номера карты"""

    @pytest.mark.parametrize(
        "card_number, expected",
        [
            ("1234567890123456", "1234 56** **** 3456"),
            ("1111222233334444", "1111 22** **** 4444"),
            ("5555666677778888", "5555 66** **** 8888"),
            ("9876543210987654", "9876 54** **** 7654"),
        ],
    )
    def test_mask_card_number_valid(self, card_number, expected):
        """Корректное маскирование номера карты"""
        assert get_mask_card_number(card_number) == expected

    def test_mask_card_number_empty(self):
        """Пустая строка возвращает пустую строку"""
        assert get_mask_card_number("") == ""

    def test_mask_card_number_short(self):
        """Короткий номер карты вызывает ошибку"""
        with pytest.raises(ValueError, match="Номер карты слишком короткий"):
            get_mask_card_number("1234")

class TestGetMaskAccount:
    """Тесты для маскирования номера счета"""

    @pytest.mark.parametrize(
        "account_number, expected",
        [
            ("12345678901234567890", "**7890"),
            ("98765432109876543210", "**3210"),
            ("0000111122223333", "**3333"),
        ],
    )
    def test_mask_account_valid(self, account_number, expected):
        """Корректное маскирование номера счета"""
        assert get_mask_account(account_number) == expected

    def test_mask_account_empty(self):
        """Пустая строка возвращает пустую строку"""
        assert get_mask_account("") == ""

    def test_mask_account_short(self):
        """Короткий номер счета вызывает ошибку"""
        with pytest.raises(ValueError, match="Номер счета слишком короткий"):
            get_mask_account("123")
            #Мои тесты