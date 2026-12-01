# House Builder — инструкция для агента реализации
## Цель
Разработать расширяемую мобильную 3D-игру строительства и обустройства дома. Этот репозиторий содержит спецификации и проверяемые fixtures, а не Unity-проект. Не создавать код в docs-репозитории. Implementation repos: `house-builder-game` (Unity-клиент), `house-builder-admin` (веб-админка), `house-builder-server` (backend); см. docs/REPOSITORIES_AND_ADMIN.md и ADR-14. Каждый закрепляет SHA документации.
## Источники и приоритет
Сначала [HANDOFF](docs/HANDOFF.md) и [OPEN_DECISIONS](docs/OPEN_DECISIONS.md). Все открытые решения закрывать в соответствующем gate, не угадывать фактические результаты.
1. REQUIREMENTS.md — обязательный scope M, L только позднее.
2. WORLD_MODEL, ARCHITECTURE, MODULE_SYSTEM, GEOMETRY_ENGINE, STRUCTURE_RULES, TRANSACTION_MODEL, SAVE_SYSTEM — доменные правила.
3. DATA_CONTRACTS, CORE_INTERFACES, GAMEPLAY_CONTRACTS, HISTORY_AND_MIGRATIONS, schemas/ — проектные транспортные и программные контракты.
4. TRACEABILITY, TESTING, fixtures/ — критерии и эталоны.
5. ROADMAP, IMPLEMENTATION_CHECKLIST — порядок работ.
6. ARCHITECTURE_DECISIONS, ARCHITECTURE_AUDIT, EXTENSION_GUIDE — решения и риски.
При конфликте не угадывать: записать ADR/issue, предложить минимальное согласованное изменение и обновить требования/тесты. Схемы v1 пока draft, после принятия изменения версионировать.
## Неприкосновенные правила
- Pure C# domain без UnityEngine. Unity — адаптер/проекция; UI не владеет миром.
- Один project root, единый durable commit для мира, экономики, инвентаря, заказов, reward claims и истории.
- Preview без мутаций, повторная проверка revision/quote/правил, ошибки без частичных изменений.
- Stable IDs, fixed-point topology, точные предикаты, typed registry; неизвестные данные сохраняются, опасные операции fail closed.
- Новые предметы существующих типов — данные, новые механики — модули; никаких удалённых скриптов.
- Не расширять MVP многоэтажным UI, облаком, IAP, multiplayer или полноценной симуляцией жизни.
- Не считать успешный Python CI доказательством C# реализации.
## Порядок работы
Начать с IMP-01–06 (технические spikes), не с массового создания ассетов. Для каждого: небольшой прототип, повторяемые fixtures, измерения, вывод, ADR и gate. После утверждения Unity version/platform targets зафиксировать версии пакетов и toolchain. Далее IMP-07–35 по зависимостям ROADMAP.
Для каждого задания: прочитать связанные документы/тесты, определить acceptance criteria, написать failing test где применимо, реализовать минимальное решение, запустить реальную проверку, проверить diff и совместимость, обновить checklist только с evidence. Не закрывать пункт при skipped/blocked тестах. Не скрывать ошибки или ослаблять assertions для зелёного CI.
## Рекомендуемая структура implementation repo
Assets/HouseBuilder/Core/Contracts, Core/World, Core/Application; Modules/<Module>/Contracts, Domain, Application; Infrastructure/Persistence, Content; Presentation/Unity, UI, Input; Editor/Validators; Tests/EditMode, Tests/PlayMode; Docs/Decisions; fixtures mirror с pinned docs SHA. Assembly Definitions enforce dependency direction. Pure C# test harness допустим отдельно для геометрии. Это кандидат структуры, проверить при IMP-07.
## Запуск документационных проверок
python -m pip install -r tools/requirements-contracts.txt
python tools/validate_contracts.py
python tools/validate_geometry_fixtures.py
python tools/validate_traceability.py
python tools/validate_recovery_fixtures.py
python tools/validate_performance_fixtures.py
python tools/validate_security_fixtures.py
Затем соответствующие C#/Unity тесты в implementation repo. Не выдавать reference checker за production geometry.
## Отчёт каждой итерации
Указать задачу IMP-ID, затронутые файлы, commit/PR, тестовые команды и фактические результаты, риски/блокеры, следующий пункт. Процент реализации считать отдельно от документации. При отсутствии Unity/device/license явно отметить blocked; не подделывать evidence. Не хранить credentials, signing keys или реальные пользовательские сохранения в Git.

## Mandatory progressive content
Read docs/ASSET_STREAMING.md and ADR-13. Offline bootstrap + curated signed lazy asset download/cache is MVP, not R9. Prototype in IMP-05; production in IMP-27/31. Do not bundle every model or load all catalog assets into RAM. Do not depend on network for base gameplay. No remote executable code.
