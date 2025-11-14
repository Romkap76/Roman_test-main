"""
Главный скрипт для парсинга тарифов RialCom.

Скрипт выполняет:
1. Парсинг всех тарифов с сайта RialCom (https://www.rialcom.ru/internet_tariffs/)
2. Экспорт данных в Excel файл

Использование:
    python main.py
"""
import sys
from src.parsers import RialComParser
from src.exporters import ExcelExporter


class TariffParserApp:
    """
    Главное приложение для парсинга и экспорта тарифов.
    """

    def __init__(self):
        """Инициализация приложения."""
        self.parser = RialComParser()
        self.exporter = ExcelExporter("tariffs.xlsx")

    def run(self) -> None:
        """
        Запуск процесса парсинга и экспорта.
        """
        try:
            print("Начинаю парсинг тарифов с сайта RialCom...")
            print("URL:", self.parser.url)
            print("-" * 60)

            # Парсим тарифы по категориям
            tariffs_by_category = self.parser.parse_by_category()

            # Подсчитываем общее количество тарифов
            total_tariffs = sum(len(tariffs) for tariffs in tariffs_by_category.values())

            print(f"\nУспешно получено тарифов: {total_tariffs}")
            print("-" * 60)

            # Выводим статистику по категориям
            print("\nСтатистика по категориям:")
            for category_name, tariffs in tariffs_by_category.items():
                print(f"  {category_name}: {len(tariffs)} тарифов")
            print("-" * 60)

            # Экспортируем в Excel с разделением по категориям
            print("\nЭкспорт данных в Excel с разделением по категориям...")
            self.exporter.export_grouped(tariffs_by_category)

            print("\n" + "=" * 60)
            print("Работа успешно завершена!")
            print("=" * 60)

        except Exception as e:
            print(f"\nОшибка при выполнении: {e}", file=sys.stderr)
            sys.exit(1)


def main():
    """Точка входа в программу."""
    app = TariffParserApp()
    app.run()


if __name__ == "__main__":
    main()
