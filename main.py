import csv
import argparse
import sys
from tabulate import tabulate


def read_metrics(file_paths):
    """
    Читает данные из списка CSV-файлов.
    Поддерживает кодировки UTF-8 и Windows-1251.
    """
    data = []
    for path in file_paths:
        # Пытаемся определить кодировку (UTF-8 или Windows-1251 для Excel)
        encoding = 'utf-8'
        try:
            with open(path, 'r', encoding='utf-8') as f:
                f.read()
        except UnicodeDecodeError:
            encoding = 'cp1251'

        try:
            with open(path, 'r', encoding=encoding) as f:
                reader = csv.DictReader(f)
                for row in reader:
                    try:
                        # Извлекаем только нужные поля и конвертируем в числа
                        data.append({
                            'title': row['title'],
                            'ctr': float(row['ctr']),
                            'retention': float(row['retention_rate'])
                        })
                    except (ValueError, KeyError, TypeError):
                        # Пропускаем строки с ошибками данных или отсутствующими колонками
                        continue
        except FileNotFoundError:
            print(f"Ошибка: Файл {path} не найден", file=sys.stderr)
        except Exception as e:
            print(f"Не удалось прочитать {path}: {e}", file=sys.stderr)

    return data


def get_clickbait_report(videos):
    """Логика отчета 'clickbait': CTR > 15 и Retention < 40."""
    results = [
        v for v in videos
        if v['ctr'] > 15 and v['retention'] < 40
    ]

    # Сортировка по убыванию CTR
    results.sort(key=lambda x: x['ctr'], reverse=True)

    headers = ['Video Title', 'CTR (%)', 'Retention (%)']
    table = [[v['title'], v['ctr'], v['retention']] for v in results]

    return table, headers


def main():
    parser = argparse.ArgumentParser(description='Аналитика YouTube видео')
    parser.add_argument('--files', nargs='+', required=True, help='Список CSV файлов')
    parser.add_argument('--report', required=True, help='Название отчета (clickbait)')

    args = parser.parse_args()

    # Загружаем данные из всех источников
    raw_data = read_metrics(args.files)

    if not raw_data:
        print("Данные не найдены или файлы пусты.")
        return

    # Обработка отчета
    if args.report.lower() == 'clickbait':
        table_data, headers = get_clickbait_report(raw_data)

        if not table_data:
            print(f"В указанных файлах нет видео, подходящих под критерии '{args.report}'.")
        else:
            print(f"\nОТЧЕТ: {args.report.upper()}")
            print(tabulate(table_data, headers=headers, tablefmt='grid'))
    else:
        print(f"Тип отчета '{args.report}' не поддерживается.")


if __name__ == "__main__":
    main()
