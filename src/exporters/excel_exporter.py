"""
Экспорт данных в Excel файл.
"""
from typing import List, Dict
import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill

from src.models import Tariff


class ExcelExporter:
    """
    Класс для экспорта тарифов в Excel файл с разделением по категориям.
    """

    def __init__(self, filename: str = "tariffs.xlsx"):
        """
        Инициализация экспортера.

        Args:
            filename: Имя выходного файла
        """
        self.filename = filename

    def export_grouped(self, tariffs_by_category: Dict[str, List[Tariff]]) -> None:
        """
        Экспортирует тарифы в Excel файл с разделением по категориям.

        Args:
            tariffs_by_category: Словарь с категориями и списками тарифов
        """
        # Создаем новую книгу
        workbook = openpyxl.Workbook()
        sheet = workbook.active
        sheet.title = "Тарифы"

        current_row = 1

        # Заголовки колонок
        headers = ["Название тарифа", "Количество каналов", "Скорость доступа", "Абонентская плата"]

        # Экспортируем каждую категорию
        for category_name, tariffs in tariffs_by_category.items():
            # Добавляем заголовок категории
            sheet.cell(row=current_row, column=1, value=category_name)
            category_cell = sheet.cell(row=current_row, column=1)
            category_cell.font = Font(bold=True, size=12)
            category_cell.fill = PatternFill(start_color="D3D3D3", end_color="D3D3D3", fill_type="solid")
            current_row += 1

            # Добавляем заголовки колонок
            for col_idx, header in enumerate(headers, start=1):
                cell = sheet.cell(row=current_row, column=col_idx, value=header)
                cell.font = Font(bold=True)
                cell.alignment = Alignment(horizontal='center', vertical='center')
            current_row += 1

            # Добавляем тарифы категории
            for tariff in tariffs:
                row = [
                    tariff.name,
                    tariff.channels if tariff.channels is not None else "null",
                    tariff.speed,
                    tariff.price
                ]
                for col_idx, value in enumerate(row, start=1):
                    sheet.cell(row=current_row, column=col_idx, value=value)
                current_row += 1

            # Добавляем строку с итогом
            sheet.cell(row=current_row, column=1, value=f"Итого: {len(tariffs)} тарифов")
            total_cell = sheet.cell(row=current_row, column=1)
            total_cell.font = Font(italic=True)
            current_row += 1

            # Добавляем пустую строку между категориями
            current_row += 1

        # Автоматически подстраиваем ширину столбцов
        for column in sheet.columns:
            max_length = 0
            column_letter = column[0].column_letter
            for cell in column:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = min(max_length + 2, 60)
            sheet.column_dimensions[column_letter].width = adjusted_width

        # Сохраняем файл
        workbook.save(self.filename)

        total_tariffs = sum(len(tariffs) for tariffs in tariffs_by_category.values())
        print(f"Данные успешно экспортированы в файл: {self.filename}")
        print(f"Всего тарифов: {total_tariffs}")

    def export(self, tariffs: List[Tariff]) -> None:
        """
        Экспортирует список тарифов в Excel файл (устаревший метод, оставлен для совместимости).

        Args:
            tariffs: Список объектов Tariff для экспорта
        """
        # Создаем новую книгу
        workbook = openpyxl.Workbook()
        sheet = workbook.active
        sheet.title = "Тарифы"

        # Добавляем заголовки
        headers = ["Название тарифа", "Количество каналов", "Скорость доступа", "Абонентская плата"]
        sheet.append(headers)

        # Форматируем заголовки
        for cell in sheet[1]:
            cell.font = Font(bold=True)
            cell.alignment = Alignment(horizontal='center', vertical='center')

        # Добавляем данные
        for tariff in tariffs:
            row = [
                tariff.name,
                tariff.channels if tariff.channels is not None else "null",
                tariff.speed,
                tariff.price
            ]
            sheet.append(row)

        # Автоматически подстраиваем ширину столбцов
        for column in sheet.columns:
            max_length = 0
            column_letter = column[0].column_letter
            for cell in column:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = min(max_length + 2, 50)
            sheet.column_dimensions[column_letter].width = adjusted_width

        # Сохраняем файл
        workbook.save(self.filename)
        print(f"Данные успешно экспортированы в файл: {self.filename}")
        print(f"Всего тарифов: {len(tariffs)}")
