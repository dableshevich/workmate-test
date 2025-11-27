import csv
from collections import defaultdict
from operator import itemgetter
from pathlib import Path

from tabulate import tabulate


class CSVRow:
    """Класс для строки CSV файла."""

    def __init__(self, data: dict) -> None:
        """Строка в таблице."""

        for key, value in data.items():
            formated_value = self._convert_values(value)
            setattr(self, key, formated_value)

    def _convert_values(self, value: str) -> str | float:
        """Конвертирует string в float, если возможно."""

        try:
            return float(value)
        except ValueError:
            return value

    def __getitem__(self, attr: str) -> str | float:
        """
        Возвращает значение атрибута класса, запрошенного
        в виде class_object[<attr>].
        """

        try:
            return getattr(self, attr)
        except AttributeError as err:
            raise AttributeError(
                f"У таблицы нет такой колонки: {attr}"
            ) from err


class CSVFile:
    """Класс для работы с CSV файлами."""

    def __init__(self, file_paths):
        self.data = []
        self.performance = {}
        for file_path in file_paths:
            with Path(file_path).open("r", encoding="utf-8") as csv_file:
                reader = csv.DictReader(csv_file)
                for row in list(reader):
                    self.data.append(CSVRow(row))

    def report(self, report_file_path: str | None = None):
        """Сформировать отчёт по полу performance."""

        positions = defaultdict(list)

        for csv_row in self.data:
            positions[csv_row["position"]].append(csv_row["performance"])

        for key, value in positions.items():
            self.performance[key] = sum(value) / len(value)

        results = sorted(
            self.performance.items(), key=itemgetter(1), reverse=True
        )

        self._print_report(results, report_file_path)

    def _print_report(self, report_data, report_file_path: str | None):
        """Выводит отчёт в консоль и создаёт файл, если есть путь."""

        report_table = tabulate(
            report_data, tablefmt="grid", headers=["position", "performance"]
        )
        print(report_table)

        if report_file_path:
            with Path(report_file_path).open("w", encoding="utf-8") as file:
                file.write(report_table)
