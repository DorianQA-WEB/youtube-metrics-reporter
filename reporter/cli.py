import argparse
import csv
import sys
from typing import List, Dict, Any
from tabulate import tabulate
from .reports import report_registry


def load_csv_files(file_path: List[str]) -> List[Dict[str, Any]]:
    all_data = []

    for path in file_path:
        try:
            with open(path, newline='', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    for key in ['ctr', 'retention_rate', 'views', 'likes', 'avg_watch_time']:
                        if key in row:
                            try:
                                row[key] = float(row[key])
                            except (ValueError, TypeError):
                                row[key] = None
                    all_data.append(row)
        except FileNotFoundError:
            print(f'Ошибка: файл {path} не найден.', file=sys.stderr)
        except Exception as e:
            print(f'Ошибка при чтении файла {path}: {e}', file=sys.stderr)
            sys.exit(1)
    return all_data

def main():
    parser = argparse.ArgumentParser(description='YouTube метрики – генератор отчётов')
    parser.add_argument('--files', nargs='+', required=True, help='Пути к CSV файлам')
    parser.add_argument('--report', default='clickbait', help='Тип отчёта')
    args = parser.parse_args()


    report_class = report_registry.get(args.report)
    if report_class is None:
        print(f'Ошибка: неизвестный тип отчёта "{args.report}". Доступные типы: {", ".join(report_registry.keys())}',
              file=sys.stderr)
        sys.exit(1)


    data = load_csv_files(args.files)
    report = report_class()
    result = report.generate_report(data)

    if result:
        headers = ['title', 'ctr', 'retention_rate']
        table = [[row[h] for h in headers] for row in result]
        print(tabulate(table, headers=headers, tablefmt='grid'))
    else:
        print('Нет данных, удовлетворяющих условиям отчета.')


if __name__ == '__main__':
    main()
