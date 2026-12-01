# Расширение игры — v1.5
## EXT-01 Типы расширений
A: новый предмет, материал или сезонная коллекция — только данные и ассеты существующих типов. B: новый параметрический строительный элемент — provider, правила, definition, fixtures, адаптер рендера. C: новая механика — compiled module, manifest, typed components, commands, queries, migrations, tools и tests. D: серверная функция — отдельная модель доверия, API и release gate. Не загружать исполняемый код через data pack.
## EXT-02 Обязательный контракт
Каждый модуль объявляет moduleId/version/coreApiRange, dependencies, component/command/event IDs, собственные коллекции, codecs, rules, capabilities, tools, lifecycle и resource budgets. Manifest JSON v1 является минимальным транспортным профилем; дополнительные registrations пока описаны в коде, не вставляются в закрытую JSON schema. Core предоставляет read-only queries, planning context, registered write sets, durable transaction coordinator, clock и postcommit events. Изменение чужой коллекции требует согласованного изменения через её владельца. Нельзя обойти preview, quote, revision, storage или security.
## EXT-03 Сценарий: новогодняя коллекция
Definition дерева содержит Placement, Collision, Surface с устойчивыми socket keys; игрушки используют Attachment, гирлянды — базовый Lighting. Новый pack включает локализацию, модели, лицензии, цены, pinned definitions. Новая категория появляется из taxonomy. Pack может быть встроен в приложение либо доставлен как curated signed visual pack без нового бинарника уже в MVP (ADR-13, ASSET_STREAMING); расширенные gameplay/data packs — R9. Удаление дерева требует разрешения зависимостей; отключение коллекции не удаляет старый дом. Тест: CAT-T01/02/10, PL-T03/04, EX-T01.
## EXT-04 Сценарий: Gardening (первый тестовый модуль)
Dependencies: base placement, inventory, clock capability; no Core implementation changes. Growth state: speciesRef, stage, progressTicks, moisture, lastEvaluatedTick; Waterable definition: accepted resource, amount, thresholds. Все численные units и bounds определяются schema модуля. Команда WaterPlant(targetId, resourceEntryId, amount) валидирует ownership, наличие компонента, доступный ресурс и лимит moisture; staging списывает ресурс и обновляет компонент в одном change set. Событие PlantWatered публикуется после commit. Growth tick ограничивает catch-up, не выдаёт награды из frame callback. Старое декоративное растение не получает механику без явной миграции. Отключённый модуль сохраняет payload, прекращает ticks; повторное включение не дублирует подписки. Proof: EX-T02/05/06, MOD-T06/07. Полная симуляция сада — R8.
## EXT-05 Сценарий: Electricity и Water
Utility network module регистрирует ports с stable IDs, type, direction, capacity, host/anchor; edges соединяют совместимые порты, не произвольные GameObjects. Состояние сети authoritative; визуальные кабели/трубы и solved flow — derived. Команды Connect/Disconnect/Toggle проверяют endpoints, правила сети, стоимость, зависимости. Циклы разрешены или запрещены конкретным solver, не смешивать с DAG владения. Без Electricity свет остаётся декоративным; подключение меняет режим только явно. Water и Heating используют общие versioned port capabilities, не требуют зависимости Core от Electricity. Удаление стены показывает кабели/трубы в preview. Solver, units, topology limits и migration policy требуют отдельной спецификации R8.
## EXT-06 Сценарий: новая лестница
Definition + StairGeometryProvider + StructureRule + SurfaceProvider; соединяет два уровня, проверяет footprint, clearance, opening, support. Лестница и вырез slab — единая команда. В R1/R2 test provider доказывает extensibility без выпуска многоэтажного UI. Production лестница R7. Сохранение через extension entity/typed payload, регистрация serializer; неизвестный provider блокирует зависимую область. EX-T03, STR-T05/06.
## EXT-07 Сценарий: персонажи и питомцы
Navigation reads committed geometry revision; движение и анимация — проекции, authoritative needs/action state — отдельный модуль. Pathfinding ограничен доступными уровнями, дверями и surfaces; при изменении дома invalidate paths, не телепортировать сквозь стены. Interactions через ActionDescriptor, reservations и result commands. Не наказывать игрока за офлайн отсутствие. Без модуля дом остаётся обычным редактором. R8, FUT-T01/02.
## EXT-08 Сценарий: производство, аренда, бизнес
Recipes, contracts, production jobs и property income — независимые registries. Резервы, затраты, результат и reward dedup в общем durable root. Нельзя получать средства из Creative или повторно выдавать доход при изменении системных часов. Межпроектный рынок, реальные покупки и мультиплеер требуют server-authoritative ledger и отдельной архитектуры; не обещать атомарность независимых локальных файлов. R9/R10.
## EXT-09 Checklist подключения
1. Определить scope и владельца данных.
2. Зарегистрировать namespaced IDs и зависимости; проверить отсутствие циклов.
3. Определить schema, codec, migration, unknown-state behavior.
4. Реализовать pure planner и rules, явные write sets.
5. Зарегистрировать UI tools/actions, localization и assets.
6. Проверить offline, fail-closed, cancellation, undo policy, save/reload.
7. Проверить budgets и EX-T01–08 по применимости; зафиксировать diff Core.
8. Выпустить после соответствующего roadmap gate.
## Статус
Это контракт расширяемости и примеры проектирования, не реализация модулей. Точные API, схемы payload и simulation rules будущих систем определяются перед соответствующим релизом; не включать их в MVP автоматически.
