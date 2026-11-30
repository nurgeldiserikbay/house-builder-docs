# Матрица трассировки — v1.0 draft
Baseline: 6246ca6d2863b8d7aaa4122d5450aa2c4e3e7341. M — MVP, L — будущие релизы. Все сценарии planned; таблица автоматически извлечена из REQUIREMENTS и дополнена указанными проверками. Наличие ID не доказывает достаточность теста. Проверка существования всех ссылок выполняется отдельным проходом.

| Требование | Scope | Сценарии | Статус |
|---|---|---|---|
| FR-01 | M | GDD-T01, GDD-T04, GDD-T13 | planned |
| FR-02 | M | GDD-T03, GDD-T12, ECO-T12 | planned |
| FR-03 | M | GDD-T02 | planned |
| FR-04 | M | GEO-T01, GEO-T02 | planned |
| FR-05 | M | GEO-T03, GEO-T04, GEO-T05 | planned |
| FR-06 | M | GEO-T06, GEO-T07 | planned |
| FR-07 | M | GEO-T08, GEO-T09 | planned |
| FR-08 | M | STR-T01, GEO-T10, GEO-T12 | planned |
| FR-09 | M | STR-T07, STR-T08, PL-T04, UX-T07 | planned |
| FR-10 | M | STR-T03, STR-T04, STR-T10 | planned |
| FR-11 | L | STR-T05, STR-T06, STR-T09 | planned |
| FR-12 | M | MAT-T01, MAT-T09, MAT-T10 | planned |
| FR-13 | M | MAT-T03, MAT-T04, MAT-T07, MAT-T11 | planned |
| FR-14 | M | MAT-T02, MAT-T05, MAT-T06 | planned |
| FR-15 | M | PL-T01, PL-T02, PL-T14 | planned |
| FR-16 | M | PL-T03, PL-T04, PL-T05, PL-T06 | planned |
| FR-17 | M | PL-T07, PL-T08 | planned |
| FR-18 | M | ECO-T01, ECO-T06, ECO-T10, ECO-T11 | planned |
| FR-19 | M | ECO-T18, ECO-T19, ECO-T21 | planned |
| FR-20 | M | ECO-T02, ECO-T03, ECO-T04, ECO-T05 | planned |
| FR-21 | M | ECO-T08, ECO-T09 | planned |
| FR-22 | M | ECO-T13, ECO-T15, ECO-T16, ECO-T22, GDD-T14 | planned |
| FR-23 | M | LAND-T01, LAND-T02, LAND-T09, LAND-T10 | planned |
| FR-24 | L | LAND-T03, LAND-T04, LAND-T05, LAND-T06, LAND-T07, LAND-T08, LAND-T13, LAND-T14, FUT-T04 | planned |
| FR-25 | M | CAT-T01, CAT-T02 | planned |
| FR-26 | M | CAT-T04, CAT-T05, CAT-T06, CAT-T07, CAT-T08, CAT-T13, CAT-T16, CAT-T17 | planned |
| FR-27 | L | CAT-T03, CAT-T09 | planned |
| FR-28 | M | SAVE-T01, SAVE-T02, SAVE-T18 | planned |
| FR-29 | M | SAVE-T03, SAVE-T04, SAVE-T05, SAVE-T06, SAVE-T07 | planned |
| FR-30 | M | SAVE-T08, SAVE-T09, SAVE-T10, SAVE-T11, SAVE-T12 | planned |
| FR-31 | M | SAVE-T14, SAVE-T15 | planned |
| FR-32 | L | SAVE-T16, FUT-T03 | planned |
| FR-33 | M | UX-T01, UX-T02, UX-T03, UX-T04, UX-T05, UX-T06, UX-T17, UX-T18, UX-T22 | planned |
| FR-34 | M | GDD-T09, UX-T12, PERF-T12, GDD-T11, UX-T21 | planned |
| FR-35 | L | FUT-T01 | planned |
| FR-36 | M | GDD-T07, GDD-T15 | planned |
| FR-37 | M | MOD-T02, MOD-T03, MOD-T09 | planned |
| FR-38 | M | MOD-T04, MOD-T05 | planned |
| FR-39 | L | FUT-T02 | planned |
| FR-40 | M | UX-T13, CAT-T14 | planned |
| NFR-01 | M | WM-T10 | planned |
| NFR-02 | M | TX-T01, TX-T02, TX-T03, TX-T04, TX-T05, TX-T06, TX-T07, TX-T08 | planned |
| NFR-03 | M | MOD-T10 | planned |
| NFR-04 | M | CAT-T17, SAVE-T14 | planned |
| NFR-05 | M | PERF-T01, PERF-T03, PERF-T04, PERF-T11, PERF-T16, PERF-T17, PERF-T18, PERF-T19 | planned |
| NFR-06 | M | UX-T08, UX-T13, UX-T14 | planned |
| NFR-07 | M | DOC-T01 | planned |

## Дополнительные критерии
DOC-T01: каждый M FR/NFR имеет владельца, обязательный сценарий, фактический evidence перед релизом; future не выдаётся за passed.
GDD-T11: переключение day/evening сохраняет геометрию и экономику; только разрешённые параметры окружения изменяются.
FUT-T01: первый человек/персонаж использует существующую модель мира, навигацию и действия, сохраняется и восстанавливается; подробные критерии перед R8.
FUT-T02: каждый новый функциональный модуль проходит EX-T01–08 по применимости, отдельную спецификацию и миграции; подробные критерии перед R8/R9.
FUT-T03: облачные конфликты, права доступа, посещение и конкурентное редактирование имеют независимые тесты до R10.
FUT-T04: бассейн/выемка рельефа валидируются атомарно, не нарушают опоры и сохраняются; подробные критерии перед R7.

Итого: 47 требований. Это индекс, а не финальный аудит. Future IDs — резерв критериев, не полные тест-кейсы. Проверки CAT удалённой доставки, SEC online и SAVE cloud не блокируют локальный MVP согласно TESTING.

## Автоматический контроль
 tools/validate_traceability.py сверяет 47 требований, уникальность строк и наличие определений сценариев. Успешный CI подтверждает существование ссылок, не полноту тестового покрытия. Future scenarios остаются проектными.
