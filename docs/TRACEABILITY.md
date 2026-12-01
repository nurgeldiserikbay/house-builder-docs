# Матрица трассировки — v1.0 draft
Reviewed baseline: 7c6fc498f81176d14863d26751e6374dfc94e9d7. M — MVP, L — будущие релизы. Все сценарии planned; таблица автоматически извлечена из REQUIREMENTS и дополнена указанными проверками. Наличие ID не доказывает достаточность теста. Проверка существования всех ссылок выполняется отдельным проходом.

| Требование | Scope | Сценарии | Статус | Workstream | Implementation gate |
|---|---|---|---|---|---|
| FR-01 | M | GDD-T01, GDD-T04, GDD-T13, GP-T11, UX-T20, CAT-T12 | planned | Product | IMP-24/26 |
| FR-02 | M | GDD-T03, GDD-T12, ECO-T12, ECO-T32 | planned | Product | IMP-24/26 |
| FR-03 | M | GDD-T02, GDD-T16 | planned | Product | IMP-24/26 |
| FR-04 | M | GEO-T01, GEO-T02, GEO-T16, GEO-T13, GEO-T15, GEO-T21, GEO-T22 | planned | Construction | IMP-13–20 |
| FR-05 | M | GEO-T03, GEO-T04, GEO-T05, GEO-T11 | planned | Construction | IMP-13–20 |
| FR-06 | M | GEO-T06, GEO-T07, GEO-T17, GP-T13 | planned | Construction | IMP-13–20 |
| FR-07 | M | GEO-T08, GEO-T09, GEO-T18 | planned | Construction | IMP-13–20 |
| FR-08 | M | STR-T01, GEO-T10, GEO-T12, GEO-T19, GEO-T20, STR-T13, STR-T02, STR-T14 | planned | Construction | IMP-13–20 |
| FR-09 | M | STR-T07, STR-T08, PL-T04, UX-T07, STR-T15, WM-T03, WM-T04 | planned | Construction | IMP-13–20 |
| FR-10 | M | STR-T03, STR-T04, STR-T10, STR-T11, STR-T12 | planned | Construction | IMP-13–20 |
| FR-11 | L | STR-T05, STR-T06, STR-T09 | planned | Construction expansion | R7 |
| FR-12 | M | MAT-T01, MAT-T09, MAT-T10, MAT-T15 | planned | Renovation | IMP-21 |
| FR-13 | M | MAT-T03, MAT-T04, MAT-T07, MAT-T11, MAT-T13, MAT-T14, MAT-T08, MAT-T12 | planned | Renovation | IMP-21 |
| FR-14 | M | MAT-T02, MAT-T05, MAT-T06, GP-T06 | planned | Renovation | IMP-21 |
| FR-15 | M | PL-T01, PL-T02, PL-T14, PL-T16, PL-T17 | planned | Placement | IMP-22 |
| FR-16 | M | PL-T03, PL-T04, PL-T05, PL-T06, PL-T18, PL-T19, GP-T04, GP-T05, WM-T01, PL-T15 | planned | Placement | IMP-22 |
| FR-17 | M | PL-T07, PL-T08 | planned | Placement | IMP-22 |
| FR-18 | M | ECO-T01, ECO-T06, ECO-T10, ECO-T11, ECO-T24, ECO-T25, ECO-T07, GP-T01, GP-T12, PL-T10, PL-T11 | planned | Economy | IMP-23/25 |
| FR-19 | M | ECO-T18, ECO-T19, ECO-T21 | planned | Economy | IMP-23/25 |
| FR-20 | M | ECO-T02, ECO-T03, ECO-T04, ECO-T05, ECO-T23, TX-T09, TX-T10, GP-T02, GP-T03, UX-T09, PL-T09, SEC-T07 | planned | Economy | IMP-23/25 |
| FR-21 | M | ECO-T08, ECO-T09, GP-T09, HIST-T01, HIST-T02, HIST-T03, HIST-T04, HIST-T05, ECO-T28, ECO-T29 | planned | Economy | IMP-23/25 |
| FR-22 | M | ECO-T13, ECO-T15, ECO-T16, ECO-T22, GDD-T14, ECO-T26, ECO-T27, UX-T19, ECO-T14, ECO-T17, GP-T07, GP-T08, ECO-T30, ECO-T31, ECO-T33, GDD-T05, GDD-T06 | planned | Economy | IMP-23/25 |
| FR-23 | M | LAND-T01, LAND-T02, LAND-T09, LAND-T10, LAND-T16, LAND-T17, LAND-T18, LAND-T12 | planned | Terrain | IMP-27 |
| FR-24 | L | LAND-T03, LAND-T04, LAND-T05, LAND-T06, LAND-T07, LAND-T08, LAND-T13, LAND-T14, FUT-T04, LAND-T19, LAND-T11, LAND-T15, WM-T02 | planned | Terrain expansion | R7 |
| FR-25 | M | CAT-T01, CAT-T02, CAT-T18, CAT-T19, CAT-T10, EX-T01, MOD-T01, REPO-T03 | planned | Catalog | IMP-11/27 |
| FR-26 | M | CAT-T04, CAT-T05, CAT-T06, CAT-T13, CAT-T16, CAT-T17, CAT-T20, CAT-T11 | planned | Catalog | IMP-11/27 |
| FR-27 | M | CAT-T03, CAT-T07, CAT-T08, CAT-T09, ASSET-T01, ASSET-T02, ASSET-T03, ASSET-T04, ASSET-T05, ASSET-T06, ASSET-T07, ASSET-T08, ASSET-T09, ASSET-T10, ASSET-T11, ASSET-T12, SEC-T06, REPO-T02, REPO-T05 | planned | Content delivery | IMP-05/27/31 |
| FR-28 | M | SAVE-T01, SAVE-T02, SAVE-T18, HIST-T06, GP-T10, SAVE-T13 | planned | Persistence | IMP-12/32 |
| FR-29 | M | SAVE-T03, SAVE-T04, SAVE-T05, SAVE-T06, SAVE-T07, SAVE-T21, SAVE-T22, SAVE-T23, SAVE-T19, SAVE-T20, UX-T10, SAVE-T17 | planned | Persistence | IMP-12/32 |
| FR-30 | M | SAVE-T08, SAVE-T09, SAVE-T10, SAVE-T11, SAVE-T12, SAVE-T24, MIG-T05, MIG-T06, MIG-T07, MIG-T01, MIG-T02, MIG-T03, MIG-T04, CAT-T15, EX-T08, WM-T08, UX-T11 | planned | Persistence | IMP-12/32 |
| FR-31 | M | SAVE-T14, SAVE-T15, SAVE-T25, SAVE-T26, SEC-T08, SEC-T11 | planned | Persistence | IMP-12/32 |
| FR-32 | L | SAVE-T16, FUT-T03, SEC-T12, SEC-T13 | planned | Online | R10 |
| FR-33 | M | UX-T01, UX-T02, UX-T03, UX-T04, UX-T05, UX-T06, UX-T17, UX-T18, UX-T22 | planned | Presentation | IMP-19/28 |
| FR-34 | M | GDD-T09, UX-T12, PERF-T12, GDD-T11, UX-T21 | planned | Presentation | IMP-19/28 |
| FR-35 | L | FUT-T01 | planned | Life simulation | R8 |
| FR-36 | M | GDD-T07, GDD-T15, SEC-T10, SEC-T19, GDD-T08 | planned | Product | IMP-24/26 |
| FR-37 | M | MOD-T02, MOD-T03, MOD-T09, MOD-T11, MOD-T12, MOD-T13, EX-T02, EX-T03, EX-T04, EX-T07, MOD-T06, MOD-T07, UX-T15 | planned | Modules | IMP-10/33 |
| FR-38 | M | MOD-T04, MOD-T05, EX-T05, EX-T06, PL-T12, PL-T13, MOD-T08, ECO-T20 | planned | Modules | IMP-10/33 |
| FR-39 | L | FUT-T02 | planned | Future mechanics | R8–R9 |
| FR-40 | M | UX-T13, CAT-T14 | planned | Localization | IMP-29 |
| NFR-01 | M | WM-T10, WM-T11, WM-T12, WM-T13, GEO-T14, WM-T07, WM-T09 | planned | Core | IMP-08 |
| NFR-02 | M | TX-T01, TX-T02, TX-T03, TX-T04, TX-T05, TX-T06, TX-T07, TX-T08, TX-T09, TX-T10, TX-T11, TX-T12, TX-T13, TX-T14, WM-T05, WM-T06 | planned | Transactions | IMP-09 |
| NFR-03 | M | MOD-T10 | planned | Architecture | IMP-10 |
| NFR-04 | M | CAT-T17, SAVE-T14, SEC-T01, SEC-T02, SEC-T03, SEC-T16, SEC-T17, SEC-T18, SEC-T20, SEC-T09, SEC-T14, SEC-T15, SEC-T21, SEC-T04, SEC-T05, REPO-T04 | planned | Security | IMP-31 |
| NFR-05 | M | PERF-T01, PERF-T03, PERF-T04, PERF-T11, PERF-T16, PERF-T17, PERF-T18, PERF-T19, PERF-T02, PERF-T05, PERF-T06, PERF-T07, PERF-T08, PERF-T09, PERF-T10, PERF-T13, PERF-T14, PERF-T15 | planned | Performance | IMP-30 |
| NFR-06 | M | UX-T08, UX-T13, UX-T14, UX-T16, GDD-T10 | planned | Presentation | IMP-29 |
| NFR-07 | M | DOC-T01, REPO-T01, REPO-T06 | planned | QA/release | IMP-34/35 |

## Дополнительные критерии
DOC-T01: каждый M FR/NFR имеет владельца, обязательный сценарий, фактический evidence перед релизом; future не выдаётся за passed.
GDD-T11: переключение day/evening сохраняет геометрию и экономику; только разрешённые параметры окружения изменяются.
FUT-T01: первый человек/персонаж использует существующую модель мира, навигацию и действия, сохраняется и восстанавливается; подробные критерии перед R8.
FUT-T02: каждый новый функциональный модуль проходит EX-T01–08 по применимости, отдельную спецификацию и миграции; подробные критерии перед R8/R9.
FUT-T03: облачные конфликты, права доступа, посещение и конкурентное редактирование имеют независимые тесты до R10.
FUT-T04: бассейн/выемка рельефа валидируются атомарно, не нарушают опоры и сохраняются; подробные критерии перед R7.

Итого: 47 требований. Это индекс, а не финальный аудит. Future IDs — резерв критериев, не полные тест-кейсы. Проверки curated remote asset delivery обязательны для MVP; SEC online и SAVE cloud остаются future.

## Автоматический контроль
 tools/validate_traceability.py сверяет 47 требований, уникальность строк и наличие определений сценариев. Успешный CI подтверждает существование ссылок, не полноту тестового покрытия. Future scenarios остаются проектными.

Workstream — назначенная область ответственности, не конкретный утверждённый сотрудник. Все 47 строк сохраняют статус planned до реализации. Future gates не блокируют MVP.
