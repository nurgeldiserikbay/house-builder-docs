# House Builder — документация

Рабочее название. Проект мобильной 3D-песочницы: от пустого участка до строительства, ремонта, обустройства и жизни в собственном доме. Главный принцип — ограничивать объём первой версии, но не возможности дальнейшего расширения.

## С чего начать
Прочитайте **[Как устроен House Builder — обзор архитектуры](docs/OVERVIEW.md)**: репозитории, слои клиента, путь команды игрока, сохранения, расширение, доставка контента, ключевые решения с причинами, структура кода R1 и текущий статус.

## Документы
- [Обзор архитектуры (начать отсюда)](docs/OVERVIEW.md)
- [Концепция и требования](docs/VISION.md)
- [Архитектура и расширяемость](docs/ARCHITECTURE.md)
- [Строительное ядро](docs/BUILDING_ENGINE.md)
- [Модель мира](docs/WORLD_MODEL.md)
- [Модули и компоненты](docs/MODULE_SYSTEM.md)
- [Транзакции и история](docs/TRANSACTION_MODEL.md)
- [Геометрия и топология](docs/GEOMETRY_ENGINE.md)
- [Конструктивные правила и перестройка](docs/STRUCTURE_RULES.md)
- [Размещение и взаимодействия](docs/PLACEMENT_SYSTEM.md)
- [Ремонт и материалы](docs/MATERIALS_AND_RENOVATION.md)
- [Ландшафт и рельеф](docs/TERRAIN_AND_LANDSCAPE.md)
- [Каталог и контентные пакеты](docs/CONTENT_PIPELINE.md)
- [Геймдизайн и игровой цикл](docs/GDD.md)
- [Экономика, магазин и задания](docs/ECONOMY.md)
- [Сохранения и миграции](docs/SAVE_SYSTEM.md)
- [Функциональные требования](docs/REQUIREMENTS.md)
- [Интерфейс и управление](docs/UI_UX.md)
- [Графика и производительность](docs/PERFORMANCE.md)
- [Шаблон отчёта измерений](docs/BENCHMARK_REPORT_TEMPLATE.md)
- [Безопасность и приватность](docs/SECURITY.md)
- [Стратегия тестирования](docs/TESTING.md)
- [Дорожная карта](docs/ROADMAP.md)
- [Чеклист реализации](IMPLEMENTATION_CHECKLIST.md)
- [Архитектурные решения ADR](docs/ARCHITECTURE_DECISIONS.md)
- [Архитектурный аудит и риски](docs/ARCHITECTURE_AUDIT.md)
- [Матрица трассировки требований](docs/TRACEABILITY.md)
- [Форматы данных](docs/DATA_CONTRACTS.md)
- [Контракты строительного ядра](docs/CORE_INTERFACES.md)
- [Контракты экономики и игровых действий](docs/GAMEPLAY_CONTRACTS.md)
- [История и миграции](docs/HISTORY_AND_MIGRATIONS.md)
- [Геометрические fixtures](fixtures/geometry/)
- [JSON Schema](schemas/)
- [Примеры и тестовые данные](fixtures/schema/)
- [Автоматическая проверка контрактов](tools/validate_contracts.py)
- [Руководство по расширениям](docs/EXTENSION_GUIDE.md)
- [Инструкция для Claude](CLAUDE.md)
- [Критерии передачи в реализацию](docs/DELIVERY_GATES.md)
- [Реестр финальной проверки](docs/REVIEW_EVIDENCE.md)
- [Пакет передачи в реализацию](docs/HANDOFF.md)
- [Реестр открытых решений](docs/OPEN_DECISIONS.md)
- [Контроль готовности](MASTER_CHECKLIST.md)

Статус: спецификация утверждается по мере прототипов; реализация идёт в `house-builder-game` (R1 прототипы в работе, далее R2 — см. обзор). Все технические решения предварительные до проверки прототипами. Новые механики и контент должны сохранять совместимость существующих домов. Документация ведётся на русском языке; идентификаторы и контракты — на английском.

Дополнительные проверки: [геометрические эталоны](fixtures/geometry/structures.v1.json), [reference checker](tools/validate_geometry_fixtures.py), [трассировка](tools/validate_traceability.py).

- [Постепенная загрузка ассетов и кэш](docs/ASSET_STREAMING.md)
- [Репозитории, админка и сервер](docs/REPOSITORIES_AND_ADMIN.md)
