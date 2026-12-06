# House Builder — пакет передачи в реализацию
> Обзор устройства системы и текущий статус реализации: [OVERVIEW](OVERVIEW.md). Разделы ниже — исторический пакет передачи на момент начала R1.

Reviewed baseline: 7c6fc498f81176d14863d26751e6374dfc94e9d7. Verified docs CI: https://github.com/nurgeldiserikbay/house-builder-docs/actions/runs/46360673886 .
## Статус
Текстовый аудит A–I выполнен; это не утверждение production readiness. 20/20 пакетов специфицированы; строгая исходная шкала MASTER_CHECKLIST сохраняет 40/60 до принятия критериев и evidence. 35 implementation tasks remain planned, 0 completed. 
## Старт Claude
1. Implementation repositories созданы (OD-01 resolved): `house-builder-game` (Unity), `house-builder-admin`, `house-builder-server`; см. REPOSITORIES_AND_ADMIN и ADR-14. Не писать код в docs repository.
2. Pin текущий проверенный docs SHA; читать CLAUDE.md, REQUIREMENTS, TRACEABILITY, OPEN_DECISIONS и IMPLEMENTATION_CHECKLIST.
3. Начать IMP-01: минимальный pure C# geometry prototype с exact predicates и topology fixtures; проверить T/X, fractional intersection, nested rooms и open chains. Сравнить реальный алгоритм с ожидаемыми результатами, зафиксировать ограничения и ADR.
4. IMP-02 registry/codec IL2CPP, IMP-03 durable storage Android, IMP-04 mesh/collider/input, IMP-05 asset/device baseline, IMP-06 economy simulation. Разрешать зависимости по ROADMAP; не масштабировать контент до S1–S5.
5. По результатам S1–S6 принять или пересмотреть ADR, обновить спецификацию и только затем закрывать R1. Далее core, building vertical slice, design/economy, polish, release.
## Evidence summary
Last verified baseline: 20 schemas, 46 schema fixtures, 22 geometry fixtures, 6 save integrity vectors, 9 recovery selection cases, 7 metric cases, 19 security vectors; 47 requirements with workstreams and gates. All are docs/reference checks, not C# tests or real device measurements. New handoff commit requires its own CI.
## Do not infer
Нет утверждённых цен, art style, target device list (Unity 6000.6.8f1 и targetSdk 36 выбраны владельцем, minSdk 26 — предложение, ADR-18), measured FPS, production geometry or storage guarantees. Не обещать сроки, не отмечать IMP done без тестов. Новые механики R7–R10 не входят в MVP.
## Handoff decision
Документация достаточна для начала ограниченных исследовательских прототипов после выбора implementation repo; не утверждена для полного production rollout. OPEN_DECISIONS is the consolidated blocking register.

## Scope amendment ADR-13
Owner requested progressive asset downloads. Curated signed optional visual delivery is now MVP; offline base remains mandatory. See ASSET_STREAMING; revalidate affected gates in S5/R6. Prior audit baseline predates this change.

## Проход J — закрытие пробелов перед R1 (2026-12-01)
Baseline 6ed676ad48f940eebf450074f0cf615b7b637d01 (включает ADR-13). Добавлены: структура репозиториев и граница админки (ADR-14); барьер истории при награде (ADR-15, решение владельца); ADR-16/17 для циклов заказов и области прогресса (решения владельца); команды редактирования параметров конструкций, заказов, blueprint, стеков и метаданных комнат; привязка к диагоналям GEO-11; пристройка и зависимые slab/roof STR-08; tutorial вне snapshot; синхронизация противоречий ADR-13 (EXT-03, AUD-11, SEC-T06), компонентов ядра и deadline заданий; все определённые test IDs привязаны к требованиям, валидатор трассировки проверяет отсутствие сирот. Новый baseline фиксируется после merge и CI.
