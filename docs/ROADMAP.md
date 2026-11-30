# Дорожная карта и релизные ворота — v0.7
## Принцип
Порядок определяется зависимостями и рисками, не количеством экранов. Сначала доказать строительное ядро и расширяемость, потом масштабировать контент. Unity/C#/URP и Android-first — предварительные решения до spikes. Сроки не утверждены; оценка после вертикального среза.
## R0 — завершение проектирования
Аудит VISION/GDD/REQUIREMENTS, scope MVP, архитектурные ADR, traceability, register рисков. Gate: нет скрытых противоречий; нерешённые вопросы имеют owner, способ проверки и блокирующий этап.
## R1 — технические исследования
S1 exact geometry: T/X, rational intersections, nested rooms, polygon offset/union, triangulation.
S2 module registry + component codec + IL2CPP, test Gardening extension.
S3 durable saves/crash injection на Android, transaction replay/dedup.
S4 Unity mesh/collider/surface consistency, cutaway, touch.
S5 content import/addressables, sample furniture, licensing, progressive signed delivery/cache prototype, install size and performance baseline.
S6 pricing and gameplay onboarding simulation.
Gate: recorded fixtures/results, ADR по каждому spike, доказательство жизнеспособности или пересмотр архитектуры; не начинать массовый контент при провале S1–S5.
## R2 — Foundation
Core contracts, WorldState, stable IDs, command coordinator, rules, module registry, catalog, local persistence, test harness, CI. Gate: transactional world editing, invalid operations atomic, migration round-trip, architecture dependency and extension tests.
## R3 — Building vertical slice
Пустой участок, foundation, straight/diagonal wall graph, intersections, rooms, door/window, slab/ceiling, flat/simple gable roof, support rules. Plan/orbit camera, preview, undo. Gate: GEO/STR fixtures, E2E construction, save/reload and remodeling with preserved references.
## R4 — Design and economy vertical slice
Finish assignments, materials, placement and attachments, shop/inventory, quotes/ledger, Creative/Progression, tutorial, isolated order, rewards. Gate: complete E2E-01..04, no duplication, new content without Core edits.
## R5 — Content and polish
Quality art direction, offline bootstrap and verified optional asset streaming, baseline furniture and decor, flat terrain/dvor, day/evening, photo, ru/en/kk, accessibility, settings, error/recovery UX. Scope exact content count from measured pipeline capacity. Gate: approved visual sample, usability tests, asset licensing and validated catalog.
## R6 — MVP release candidate
Android device matrix, security, crash/upgrade tests, memory/thermal benchmarks, store listing, privacy disclosures as applicable, signing and rollback. No mandatory account, cloud, purchases or ads in baseline MVP. Gate: all mandatory FR/NFR pass; no critical/high blockers, measured performance; release approval by owner.
## R7 — Construction expansion
Multi-level UI, stairs, balconies, more roof types, plot expansion, several buildings, terrain sculpting, blueprint library. Each feature independently gated by geometry/support tests and migration compatibility. Old worlds continue functioning without activation of new features.
## R8 — Functional and living home
Module sequence: расширение базового Lighting и utility ports -> Electricity -> Water/Heating -> Gardening -> interactions/navigation -> pets/personages -> crafting/production. Order revised according to actual dependencies. No forced migration turning decorative objects into resource consumers without explicit policy.
## R9 — Content delivery and business
Extended signed gameplay/data packs beyond MVP curated visual delivery, optional monetization, additional properties, rental/contracts/business. Extended remote delivery and real purchases need SEC controls, platform policy review, server entitlement model and testing before enabling.
## R10 — Online/social
Cloud saves with CAS and conflict copies, account/privacy lifecycle, read-only visiting, moderation/reporting, then collaborative building with server authority. Multiplayer and public user-generated content are distinct projects with separate threat model; do not promise schedule before prototypes.
## Dependency matrix
| Workstream | Needs | Gate |
|---|---|---|
| Geometry | WorldModel, rules, exact math | Golden fixtures |
| Furniture | Geometry surfaces, catalog | Placement E2E |
| Economy | Transactions, inventory | Ledger/dedup |
| Save | Schema, module registry | Crash/recovery |
| UI | Commands, queries, projections | Device usability |
| Content | Registry, asset validation | Data-only extension |
| Utilities | Ports, interactions, ticks | Module compatibility |
| Online | Persistence, security, authority | Separate release audit |
## Change control
New feature request -> scope/owner -> dependencies -> ADR if contracts change -> migration impact -> requirements/tests -> estimate -> implementation -> evidence -> release gate. New content uses catalog pipeline; new modules have manifest, dependency graph, compatibility tests. Feature flags cannot disable mandatory integrity checks. Release scope changes update REQUIREMENTS/GDD/ROADMAP together.
## Открыто
Команда, бюджет, целевые устройства, графический стиль, модель дохода и календарь. Оценки времени после R1/R3; текущий документ не означает выполненные этапы.
