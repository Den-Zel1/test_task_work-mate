from main import get_clickbait_report
from main import read_metrics


def test_clickbait_logic():
    # Набор данных: один подходит, один нет по CTR, один нет по Retention
    data = [
        {'title': 'Clickbait', 'ctr': 20.5, 'retention': 30.0},
        {'title': 'Low CTR', 'ctr': 10.0, 'retention': 20.0},
        {'title': 'High Retention', 'ctr': 25.0, 'retention': 50.0}
    ]

    table, _ = get_clickbait_report(data)

    assert len(table) == 1
    assert table[0][0] == 'Clickbait'


def test_clickbait_sorting():
    data = [
        {'title': 'Video A', 'ctr': 16.0, 'retention': 10.0},
        {'title': 'Video B', 'ctr': 22.0, 'retention': 10.0}
    ]
    table, _ = get_clickbait_report(data)

    # Video B должно быть первым, так как CTR выше
    assert table[0][0] == 'Video B'


def test_read_metrics(tmp_path):
    # Создаем временный файл
    d = tmp_path / "subdir"
    d.mkdir()
    file = d / "test_data.csv"

    # Записываем в него тестовую строку
    content = "title,ctr,retention_rate,views,likes,avg_watch_time\nTest Video,20.0,30.0,100,10,1.5"
    file.write_text(content)

    # Проверяем чтение
    data = read_metrics([str(file)])
    assert len(data) == 1
    assert data[0]['title'] == 'Test Video'
    assert data[0]['ctr'] == 20.0
