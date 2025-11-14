"""
Базовый класс для парсеров.
"""
from abc import ABC, abstractmethod
from typing import List
from bs4 import BeautifulSoup
import requests

from src.models import Tariff


class BaseParser(ABC):
    """
    Абстрактный базовый класс для парсеров тарифов.
    """

    def __init__(self, url: str):
        """
        Инициализация парсера.

        Args:
            url: URL страницы для парсинга
        """
        self.url = url
        self.soup: BeautifulSoup = None

    def fetch_page(self) -> None:
        """
        Загружает HTML страницу и создает BeautifulSoup объект.

        Raises:
            requests.RequestException: При ошибке загрузки страницы
        """
        try:
            response = requests.get(self.url, timeout=30)
            response.raise_for_status()
            response.encoding = 'utf-8'
            self.soup = BeautifulSoup(response.text, 'html.parser')
        except requests.RequestException as e:
            raise Exception(f"Ошибка при загрузке страницы: {e}")

    @abstractmethod
    def parse(self) -> List[Tariff]:
        """
        Абстрактный метод для парсинга тарифов.

        Returns:
            Список объектов Tariff

        Raises:
            NotImplementedError: Если метод не реализован в подклассе
        """
        pass

    def extract_speed_from_text(self, text: str) -> int:
        """
        Извлекает скорость из текста и конвертирует в Мбит/с.

        Args:
            text: Текст содержащий скорость (например "до 200000 кбит/с")

        Returns:
            Скорость в Мбит/с
        """
        import re
        # Ищем число в тексте
        match = re.search(r'(\d+)', text.replace(' ', ''))
        if match:
            speed_kbps = int(match.group(1))
            # Конвертируем из кбит/с в Мбит/с
            return speed_kbps // 1000
        return 0

    def extract_price(self, text: str) -> int:
        """
        Извлекает цену из текста.

        Args:
            text: Текст содержащий цену (например "1000 руб.")

        Returns:
            Цена в рублях
        """
        import re
        # Убираем все кроме цифр
        match = re.search(r'(\d+)', text.replace(' ', ''))
        if match:
            return int(match.group(1))
        return 0
