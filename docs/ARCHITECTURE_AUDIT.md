# Перекрёстный архитектурный аудит — проход 1, v0.8
Baseline: 61293f1e5b7c47f6cdeb2c5c9def61ba4cb0e9bc. Область: VISION, ARCHITECTURE, BUILDING_ENGINE, WORLD_MODEL, MODULE_SYSTEM, TRANSACTION_MODEL, GEOMETRY_ENGINE, STRUCTURE_RULES, GDD, REQUIREMENTS, ECONOMY, SAVE_SYSTEM. Проверка текстовая, не выполнение программных тестов.
## Исправления текущего прохода
| ID | Проблема | Решение | Проверка |
|---|---|---|---|
| AUD-01 | Scope первой версии разбросан по обзорным документам | Единый приоритет REQUIREMENTS; явно один участок, здание, этаж, без прогулки/онлайн | FR-11/24/35 |
| AUD-02 | Foundation фигурирует в строительстве, но отсутствует в таблице сущностей | Добавлена отдельная запись Foundation | STR-T01 |
| AUD-03 | Несогласованная handedness доменной системы и Unity | Явный базис и отражение Z, winding | WM-T09 |
| AUD-04 | Изолированный заказ и личный кошелёк могли оказаться в двух файлах | Один durable project root с вложенным order state | ECO-T15, SAVE-T03/04 |
| AUD-05 | Ограниченное хранение command IDs не определяло отказ старого неизвестного ID | dedupFloorRevision + issuedRevision | WM-T06, SAVE-T17 |
| AUD-06 | Неясна граница synchronous validation и async projection | Проверка proposed snapshot до commit, рендер после | TX-T06, GEO-T14 |
| AUD-07 | Не определена область отказа при отсутствующем provider | Fail closed для затронутой области или всего проекта | MOD-T04, SAVE-T12 |
| AUD-08 | Reward key не различал экземпляры области | projectId+scopeInstanceId+questId+cycleId | ECO-T13 |
## Оставшиеся риски и решения
| ID | Риск | Приоритет | Ответственный workstream / gate | Закрытие |
|---|---|---|---|---|
| RISK-01 | Точные пересечения, offset/union, вложенные грани | Critical | Geometry / S1 | fixtures и fuzz |
| RISK-02 | Надёжное восстановление при crash/disk full | Critical | Persistence / S3 | Android fault injection |
| RISK-03 | Registry/codec на IL2CPP, unknown payload preservation | High | Core / S2 | extension proof |
| RISK-04 | Remap surface/room IDs при сложной перестройке | High | Geometry/Placement / R3 | split/merge golden fixtures |
| RISK-05 | Динамическое освещение, collider/mesh consistency | High | Rendering / S4 | device benchmark |
| RISK-06 | Производительность большого каталога и мира | High | Content/Rendering / S5 | measured budgets |
| RISK-07 | Экономический тупик, resale и reward abuse | High | Gameplay / S6 | simulation/playtest |
| RISK-08 | Профили опор и геометрические лимиты | High | Construction / S1,R3 | deterministic rule fixtures |
| RISK-09 | Определение целевых устройств, возраста, монетизации, художественного стиля | High | Product owner / R0,R5 | явное утверждение |
| RISK-10 | Лицензии ассетов, форматы подписей и ключи | High | Content/Security / S5,R9 | license manifest, security review |
| RISK-11 | Сложные крыши, подземные объёмы и многоэтажные соединения | Medium | Construction / R7 | отдельные спецификации |
| RISK-12 | Undo с зависимостями и наградами | High | Core/Economy / R2,R4 | TX/ECO tests |
## Следующий проход
Проверить материалы/ландшафт/каталог/UI/производительность/безопасность/тестирование/roadmap; автоматически сверить все ссылки на тестовые ID, устранить пробелы в schemas и контрактах. Не присваивать 3 балла проверяемым пакетам до завершения критериев и регистрации evidence. Технические исследования ещё не проведены.

## Проход 2 — согласованность периферийных подсистем
Baseline: 49f63e30f2d4b7f148f56241a1a9ef012c8594c4. Текстовый аудит.
- AUD-09: FinishAssignment единственный источник отделки; RoomMetadata хранит ссылки.
- AUD-10: плоский MVP и R7 ландшафт разделены.
- AUD-11: встроенный контент отделён от удалённой доставки R9. **Superseded ADR-13 (2026-11-30):** curated signed visual delivery входит в MVP; R9 — только расширенные gameplay/data packs.
- AUD-12: ошибка projection после commit не повторяет покупку.
- AUD-13: stress fixture не является обязательным объёмом MVP.
- AUD-14: scope тестов разделён; extension proof не требует полной будущей механики.
- AUD-15: базовый свет независим от Electricity.
- AUD-16: ранее проверены ссылки требований; обнаружены текстовые ссылки без конкретных ID и необходимость корректного разбора списков тестов. Полная формальная проверка остаётся открытой.
