import pytest
import csv
import tempfile
import os
from reporter.reports.clickbait import ClickBaitReport


@pytest.fixture
def sample_data():
    return [
        {'title': 'Video1', 'ctr': 18.2, 'retention_rate': 35},
        {'title': 'Video2', 'ctr': 22.5, 'retention_rate': 28},
        {'title': 'Video3', 'ctr': 9.5, 'retention_rate': 82},
        {'title': 'Video4', 'ctr': 25.0, 'retention_rate': 22},
        {'title': 'Video5', 'ctr': 19.0, 'retention_rate': 38},
        {'title': 'Video6', 'ctr': 6.0, 'retention_rate': 91},
        {'title': 'Video7', 'ctr': 21.0, 'retention_rate': 35},
        {'title': 'Video8', 'ctr': 8.5, 'retention_rate': 76},
        {'title': 'Video9', 'ctr': 16.5, 'retention_rate': 42},  # не пройдёт по удержанию
        {'title': 'Video10', 'ctr': 14.2, 'retention_rate': 68},
    ]

def test_clickbait_filter_and_sort(sample_data):
    report = ClickBaitReport()
    result = report.generate_report(sample_data)
    # Ожидаемые: Video4 (25.0,22), Video2 (22.5,28), Video7 (21.0,35), Video5 (19.0,38), Video1 (18.2,35)
    expected_titles = ['Video4', 'Video2', 'Video7', 'Video5', 'Video1']
    assert [r['title'] for r in result] == expected_titles
    assert all(r['ctr'] > 15 and r['retention_rate'] < 40 for r in result)
    # Проверка сортировки по убыванию ctr
    ctr_values = [r['ctr'] for r in result]
    assert ctr_values == sorted(ctr_values, reverse=True)

def test_clickbait_empty_if_no_match():
    data = [{'title': 'X', 'ctr': 10, 'retention_rate': 50}]
    report = ClickBaitReport()
    assert report.generate_report(data) == []

def create_temp_csv(content: str) -> str:
    """Создаёт временный CSV-файл и возвращает путь."""
    tmp = tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8')
    tmp.write(content)
    tmp.close()
    return tmp.name

def test_integration_with_cli_reading():
    # Интеграционный тест: проверяем, что cli корректно читает CSV и формирует таблицу
    from reporter.cli import load_csv_files
    csv_content = "title,ctr,retention_rate,views,likes,avg_watch_time\n"
    csv_content += "Test Vid,20.0,30.0,100,10,5.0\n"
    csv_content += "Other Vid,10.0,80.0,200,20,8.0\n"
    path = create_temp_csv(csv_content)
    try:
        data = load_csv_files([path])
        assert len(data) == 2
        assert data[0]['ctr'] == 20.0
        assert data[0]['retention_rate'] == 30.0
    finally:
        os.unlink(path)