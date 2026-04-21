# YouTube Metrics CLI Tool 📺

Анализатор YouTube-метрик для быстрого поиска кликбейтных видео.

##  Быстрый старт
1. **Установите зависимости**:
   ```bash
   uv sync
   ```
2. **Запустите отчет**:
   ```bash
   uv run main.py --files data1.csv data2.csv --report clickbait
   ```

##  Логика Clickbait
Видео попадает в отчет, если:
- **CTR > 15%**
- **Retention Rate < 40%**
Сортировка: по убыванию CTR.

##  Структура CSV
Обязательные колонки: `title`, `ctr`, `retention_rate`. Поддерживаются кодировки UTF-8 и CP1251.

##  Тесты
```bash
uv run pytest
```
