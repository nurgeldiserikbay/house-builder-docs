# Архитектура v0.1
## Принципы
Модульный монолит Unity, чистое C# ядро без Unity API; Assembly Definitions фиксируют зависимости. UI и рендеринг — проекции мира, не источник истины. Модули имеют собственное состояние, публичные контракты и тесты; циклы запрещены. Не использовать динамическую загрузку исполняемого кода из контентных пакетов.
## Слои
Core.Contracts: идентификаторы, команды, события, ошибки, версии.
Core.World: сущности, компоненты, транзакции, пространственный индекс. Core.Application: orchestration команд, revision, durable commit port; Infrastructure реализует этот порт. CompositionRoot связывает модули и адаптеры; Core не ссылается на реализации модулей. Публичные контракты зависимых возможностей размещаются в отдельной assembly Contracts соответствующего модуля. Граф зависимостей проверяется в CI.
Modules: Construction, Terrain, Interior, Placement, Inventory, Economy, Shop, Quests, Environment.
Infrastructure: persistence, migrations, Addressables, localization, optional cloud.
Presentation: UI, camera, input, geometry adapters, audio.
Editor: item/catalog/blueprint/material/quest editors, validators, thumbnails.
## Расширение
1. Новый товар существующего типа: definition + assets + localization; без изменения кода.
2. Новая комбинация компонентов: конфигурация и валидатор.
3. Новая механика: модуль с кодом, контрактами, миграцией, тестами.
4. Новая подсистема: отдельный bounded context с версионированными контрактами.
Манифест модуля содержит ID, версию, зависимости и диапазоны совместимости, регистрацию команд, правил, компонентов, сериализаторов, UI-инструментов. Загрузка в топологическом порядке; цикл/конфликт ID блокирует активацию. Отсутствующие необязательные модули сохраняют неизвестные данные, отключая опасное редактирование затронутых сущностей.
## Модель
World -> Property -> Land, Building, Landscape; Building -> Levels, StructuralElements, Openings; Rooms, surfaces, meshes and navigation derived from authoritative geometry. EntityId стабилен; DefinitionId отделён от экземпляра. Базовые компоненты MVP: Transform, Placement, Collision, Attachment, Surface, Material, Interaction, Storage, Lighting, Ownership, Value. Electrical, Water, Growth, Durability, Upgrade и прочие регистрируют будущие модули через registry, не Core (MOD-06). Версия каждого сериализуемого компонента.
## Команды и события
Preview строит план изменений без побочных эффектов. Commit проверяет revision, правила, баланс и инвентарь повторно; мир, баланс, история и состояние меняются атомарно. События публикуются после успешного commit. Критические проверки синхронны; проекции обновляются событиями. Undo/redo через обратимые изменения с проверкой зависимостей; исключить дублирование наград и валюты. При доказанном отказе до durable commit сохраняется прежнее состояние; неизвестный outcome требует recovery, а не предположения об откате.
## Контент
Пакет содержит ID/version/dependencies, schemaVersion, definitions, asset references, locales, hashes. Проверка схемы, ссылок, размеров, коллизий, бюджетов, лицензий. Новые механики поставляются обновлением приложения. Существующие ID не переиспользуются. Недоступный ассет заменяется безопасным placeholder без потери экземпляра.
## Сохранения
Versioned snapshots, atomic replacement, backup, checksum, migration chain. Миграция выполняется над копией, проверяется до замены. Неизвестные компоненты сохраняются в исходном виде. Cloud sync позже: revision conflicts, explicit conflict handling; premium entitlements server authoritative. Локальная игра не обещает полной защиты от модификации файлов.
## Экономика
Целочисленные денежные единицы, уникальные transaction IDs, атомарность покупок и строительства; creative mode отделён от progression. Магазин использует определения, а не классы предметов. Продажа, возвраты, перенос на склад и undo требуют отдельных правил.
## Производительность
Dirty-region rebuild, spatial chunks, LOD, instancing, visibility, async assets, централизованные simulation ticks. Бюджеты FPS/RAM/размеров определяются на реальных целевых устройствах.
## Агрегат и проекции
Один project root — единица durable commit, включая изолированные order worlds, кошелёк и reward ledger. Межпроектные транзакции не входят в MVP. Синхронные доменные правила строят необходимую топологию/опоры из proposed snapshot до commit; асинхронные mesh/collider/UI projections публикуются после commit с проверкой revision. Нельзя использовать устаревшую визуальную проекцию для проверки целостности. Сбой рендера не отменяет уже сохранённую операцию. Отсутствующий обязательный provider блокирует редактирование зависимой области; если область невозможно определить безопасно, весь проект read-only.
## Контроль архитектуры
Тест добавить новый диван без кода; новый компонент полива без изменений ядра; новый тип лестницы без переписывания сохранений; загрузить старый дом с отсутствующим пакетом; отклонённая транзакция оставляет мир и баланс неизменными. Контракты предварительные, требуют прототипирования.

## Матрица зависимостей сборок
| Assembly | Допустимые прямые зависимости |
|---|---|
| Core.Contracts | BCL |
| Core.World | Core.Contracts |
| Core.Application | Core.Contracts, Core.World |
| Modules.X.Contracts | Core.Contracts |
| Modules.X.Domain/Application | Core contracts/world/application и явно объявленные Modules.Y.Contracts |
| Infrastructure | Core и публичные module contracts, platform adapters |
| Presentation | Core.Contracts, публичные query/tool contracts, Unity adapters |
| CompositionRoot | concrete implementations для регистрации |
| Editor/Tests | соответствующие проверяемые сборки; production не зависит от tests/editor |
Core.World/Application не знают concrete modules. Module X не ссылается на implementation Y; dependency ranges разрешаются до FreezeRegistry. Domain geometry не зависит от Unity mesh или physics API. Runtime registry immutable; смена набора модулей требует контролируемой перезагрузки проекта, не hot reload.
