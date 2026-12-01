# Реестр открытых решений перед реализацией
Статус: proposed/blocked pending evidence. Ни один результат прототипа не заявлен.
| ID | Решение / доказательство | Ответственное направление | Gate |
|---|---|---|---|
| OD-01 | **Resolved 2026-12-01:** repositories `house-builder-game`, `house-builder-admin`, `house-builder-server` (REPOSITORIES_AND_ADMIN, ADR-14). Branch policy остаётся за владельцем | Product owner | Before IMP-01 |
| OD-02 | **Partially resolved 2026-12-01:** Unity **6000.6.8f1** выбрана владельцем (ADR-18, REPO-05). Открыто: package lock, проверка IL2CPP/codec в S2, тип лицензии Unity | Architecture | S2/IMP-07 |
| OD-03 | **Partially resolved 2026-12-01:** Android targetSdk **36** (владелец). Предложение, ждёт подтверждения: minSdk 26 (Android 8.0), только ARM64, Vulkan + OpenGL ES 3.x fallback (ADR-18). Открыто: список low/target устройств, RAM/GPU профили | Product/Performance | S4/S5 |
| OD-04 | Exact predicates, polygon offsets, triangulation, library/license, rounding and support profile | Construction | S1/R3 |
| OD-05 | Canonical JSON command digest and deterministic ID golden vectors; registry codecs | Core | S2 |
| OD-06 | Atomic marker framing, file locks, Android crash injection, save limits | Persistence | S3 |
| OD-07 | Scene and batch scope, typed payload validation, inventory group/acquisition codecs | Core/Economy | R2/R4 |
| OD-08 | Surface remap, collision tolerances, UV regions, Unity mesh/collider publish | Construction/Placement | S4/R3/R4 |
| OD-09 | Asset style, content count, pipeline, licensing and memory budget | Art/Catalog | S5/R5 |
| OD-10 | Price rounding, sell credit preview, starter grant, reward cadence, economy simulation | Economy | S6/R4 |
| OD-11 | Ledger checkpoint/retention, typed copy remap and real migration golden pairs | Persistence/Economy | R2/R6 |
| OD-12 | Landscape/portrait, UI framework, accessibility, localization and usability | Presentation | S4/R5 |
| OD-13 | Real device benchmark and approved thresholds | Performance | S4/S5/R6 |
| OD-14 | Streaming parser quotas, release permissions/network, CI dependencies/signing | Security | S3/S5/R6 |
| OD-15 | Audience, title, distribution markets and privacy policy | Product owner | Before R5/R6 |
| OD-16 | Monetization and account/cloud/social threat models | Product/Security | R9/R10 |
| OD-17 | Future stairs, terrain heights, utility systems and other module payload schemas | Module owners | R7–R10 |
| OD-18 | Named owners, implementation test evidence and release approval | Product/QA | Before each task/R6 |
| OD-19 | Signed asset delivery provider, CDN cost, bundle granularity, install/cache budgets and retention | Catalog/Security/Performance | S5/R6 |
| OD-20 | Объём админки и server в MVP: только контент или ещё цены/заказы; нужен ли backend до R10 или статический генератор манифестов | Product owner/Security | Before IMP-27 |
| OD-21 | **Resolved 2026-12-01:** claim закрывает undo/redo сцены (ADR-15) | Product owner/Economy | Before IMP-23 |
| OD-22 | **Resolved 2026-12-01:** новый оплачиваемый цикл сразу после submit, счётчик без времени (ADR-16) | Product owner/Economy | Before IMP-25 |
| OD-23 | **Resolved 2026-12-01:** кошелёк и разблокировки принадлежат проекту (ADR-17) | Product owner | Before IMP-23 |
| OD-24 | Телеметрия для метрик GDD-09: нет / локальная / opt-in remote; privacy review | Product/Security | Before R5 |
| OD-25 | Список контента MVP (предметы, материалы, заказы), art direction, UI wireframes, звук | Product/Art | Before R5 (wireframes before IMP-19) |
Each decision records alternatives, actual test evidence, chosen option, reviewer and affected ADR/schema/FR. R1 may start with reversible assumptions once implementation workspace exists. No production release while its blocking decisions remain unresolved. Future decisions do not block offline MVP. No real payments or online services in MVP.
