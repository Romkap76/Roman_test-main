"""
Модуль для работы с моделью тарифа.
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class Tariff:
    """
    Класс для представления тарифа интернет-провайдера.

    Attributes:
        name: Название тарифа
        channels: Количество каналов (для тарифов с ТВ), None для тарифов без ТВ
        speed: Скорость доступа в Мбит/с
        price: Абонентская плата в рублях за расчетный период
    """
    name: str
    channels: Optional[int]
    speed: int
    price: int

    def __repr__(self) -> str:
        """Строковое представление тарифа."""
        return (f"Tariff(name='{self.name}', channels={self.channels}, "
                f"speed={self.speed}, price={self.price})")
