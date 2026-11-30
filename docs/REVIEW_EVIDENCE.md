# Реестр финальной проверки документации
## Проход A — продукт и геймдизайн
Baseline 0c3fc429d74413624003e00532072be6ac099718; CI https://github.com/nurgeldiserikbay/house-builder-docs/actions/runs/46353339138 success. Просмотрены VISION, GDD, REQUIREMENTS, UX, ECONOMY, TRACEABILITY, ROADMAP и DELIVERY_GATES. Evidence — текстовая проверка, не playtest.
| Пакет | Результат | Остаток |
|---|---|---|
| Концепция | Все V-01–10 отображены на FR, границы MVP и будущих релизов уточнены | Аудитория, название, стиль, устройства, бюджет и коммерческая модель требуют утверждения владельца |
| Геймдизайн | Уточнены независимые проекты, стартовый участок, blueprint, нулевой баланс, repeat policy, сезонность | S6/R5: playtest, цены, темп, usability, набор ассетов |
| Функциональные требования | Расширены критерии FR-01/02/09/19/22/36, синхронизирована матрица | Семантический аудит остальных требований, владельцы и gate каждого M, новый CI |
## Исправления
REV-A01: несколько локальных проектов не откладываются, отличие от нескольких объектов недвижимости явно.
REV-A02: стартовый участок выдаётся, дополнительные платные участки — later.
REV-A03: blueprint с недостаточным бюджетом не оставляет частичного дома.
REV-A04: магазин имеет отдельный тест поиска, фильтров и вариантов.
REV-A05: повторяемые заказы разделяют тренировку и новый оплачиваемый цикл.
REV-A06: зависимости перестройки и сезонные наборы имеют дополнительные проверки.
## Решение о баллах
Все три пакета остаются 2/3: исходная методика требует принятых критериев и evidence, пользовательские решения и технические исследования ещё открыты. Не повышать баллы без закрытия или согласованного изменения методики. Следующий проход B: architecture/world/modules/transactions и schema consistency.

## Проход B — архитектура, world, modules, transactions
Baseline 60a539799d3e6cfd7558a474e335c2d834afc263; CI https://github.com/nurgeldiserikbay/house-builder-docs/actions/runs/46355864838 success. Review TX, CORE_INTERFACES, ARCHITECTURE, WORLD_MODEL, MODULE_SYSTEM, DATA_CONTRACTS и batch schema.
- REV-B01: dedup до stale revision, actor/scope binding, explicit no-op.
- REV-B02: unknown commit outcome отделён от доказанного отказа, recovery before writer.
- REV-B03: batch envelope, allowlist, один receipt, staging и rollback.
- REV-B04: ownership/scene boundaries, deterministic ID allocation и split.
- REV-B05: assembly dependency matrix, atomic registry, owner-controlled changes.
- REV-B06: устранены конкурирующие интерфейсы planner/rule на уровне проектного описания.
Открыто: S1–S3 prototypes, canonical hashing, UUID allocation vectors, typed registry/codec, durable storage, domain validation каждого batch child. JSON schema проверяет внешнюю форму и allowlist, не валидность payload каждого child; registry обязан вызвать профильный validator. Баллы остаются 2/3 до evidence и принятия критериев. Следующий проход C — геометрия и строительство.

## Проход C — строительство и геометрия
Baseline 3c9cd3f9d3e9466796ae90f79a188f470391836c; CI https://github.com/nurgeldiserikbay/house-builder-docs/actions/runs/46356862955 success. Проверены GEOMETRY_ENGINE, STRUCTURE_RULES, BUILDING_ENGINE, GEOMETRY_FIXTURES, world entity и construction command schemas.
REV-C01: ориентация колец, полигональные инварианты, derived offset отделён от authoritative coordinates.
REV-C02: reverse host remap, duplicate wall no-op, exact crossing policy.
REV-C03: floor/overhead slab имеют явную роль и elevation; обновлены обе draft v1 schemas.
REV-C04: прямоугольная gable roof в локальной системе; reference checker ограничен осевым примером.
REV-C05: лестницы R7, а не MVP; любой support cycle запрещён, новый fixture STR-T11.
REV-C06: bootstrap пустого проекта и граница контакта/пролёта vs reachability.
Открыто: S1 exact predicates, polygon offset/union, triangulation, rounding policy, S4 mesh/collider, R3 support profile, fixture полного bootstrap. Баллы 2/3 сохранены: технические доказательства не получены. Следующий проход D — placement/materials/terrain.

## Проход D — placement, materials, terrain
Baseline f667dd2fecadf924d5f4e50147635d860673b51e; CI https://github.com/nurgeldiserikbay/house-builder-docs/actions/runs/46357728063 success.
REV-D01: один canonical attachment frame, group return semantics, collision policy.
REV-D02: tagged region and explicit UV parameters in draft world entity schema.
REV-D03: furniture material slot command; no geometry mutation.
REV-D04: missing MVP yard commands PaintGround/BuildPath/BuildFence formalized with fixtures.
REV-D05: heightfield shared sample ownership and negative indices; R7 only.
Открыто: inventory group codec, extension payload codecs, numerical collision tolerances, region intersection/remap implementation, ground pricing, asset and device measurements. 2/3 сохраняются до evidence. Следующий проход E — catalog/economy.

## Проход E — catalog, economy, quests
Baseline 121312ccf6259d64ac4485171e87058e9ad223b8; CI https://github.com/nurgeldiserikbay/house-builder-docs/actions/runs/46358573118 success. Reviewed CONTENT_PIPELINE, ECONOMY, GAMEPLAY_CONTRACTS, definition/world/quest schemas.
REV-E01: wallet accountId and ledger reconciliation, order budget isolation.
REV-E02: tagged inventory stack/instance/group; acquisition cost prevents free resale loop.
REV-E03: quest claimed requires rewardClaimId, root unlock collection.
REV-E04: taxonomy schema and optional variant/price access metadata.
REV-E05: durable receipt actor/project identity, draft world fixtures synchronized.
Открыто: price rounding, sell credit preview schema, acquisition component codec, group attachment validator, taxonomy graph checks, full economy simulation S6, asset pipeline S5, ledger checkpoint design. 2/3 сохраняются до evidence. Следующий проход F — saves/migrations.

## Проход F — saves, recovery, history, migrations
Baseline a3e970470ac05a28b30e32d2da0726e9a2f8e830; CI https://github.com/nurgeldiserikbay/house-builder-docs/actions/runs/46359135797 success.
REV-F01: A/B marker schema, distinct storage generation vs gameplay revision.
REV-F02: recovery selection and nine abstract golden scenarios; uncommitted slot ignored.
REV-F03: explicit recovery for corrupt latest commit; future version not downgraded.
REV-F04: project copy typed remap, retain reward keys, fail closed on unknown refs.
REV-F05: unique migration path, lossless unknown data, independent SHA vector.
Открыто: actual Android durability, atomic marker publication/framing, file locks, canonical JSON codec, typed remap implementation, real migration golden pairs, ledger checkpoint. Баллы остаются 2/3 до evidence. Следующий проход G — UI/performance.

## Проход G — UI/UX, graphics, performance
Baseline 34ae9a507e62de7d6b4c3c989a7656bcee8c8c35; CI https://github.com/nurgeldiserikbay/house-builder-docs/actions/runs/46359452437 success.
REV-G01: order scene vs independent project clarified; explicit wallet labels.
REV-G02: input arbitration, confirm lock, background/unknown outcome recovery.
REV-G03: project creation and selection lifecycle, photo export, localization/accessibility.
REV-G04: metric definitions, per-run gates, synthetic percentile and aggregation vectors.
REV-G05: resource ownership, bounded jobs, adaptive quality without domain changes.
REV-G06: benchmark evidence template; no fabricated device values.
Открыто: device matrix, Unity UI stack, landscape confirmation, accessibility API, final budgets, visual samples, actual S4/S5/R5/R6 benchmarks. Баллы сохраняются 2/3 до evidence. Следующий проход H — security/testing.

## Проход H — security and testing
Baseline d0538cca467fc2c995a72ce3c6d053352dd14ad1; CI https://github.com/nurgeldiserikbay/house-builder-docs/actions/runs/46360349847 success.
REV-H01: provisional bounded import profile, streaming validation and logical asset keys.
REV-H02: offline APK/privacy boundaries, local deletion, log redaction, CI secret policy.
REV-H03: 19 synthetic security vectors and docs workflow timeout.
REV-H04: accountable workstreams and implementation gates for all 47 requirements.
REV-H05: runtime evidence rules, negative tests and release gates.
Открыто: measured quotas on low device, runtime streaming parser, real APK permissions/network review, signing/dependency pinning, named owners, real fault/fuzz tests, legal/privacy review before online features. Баллы остаются 2/3 до evidence. Следующий проход I — final cross-document reconciliation and handoff.

## Проход I — final cross-document reconciliation
Baseline 7c6fc498f81176d14863d26751e6374dfc94e9d7; CI https://github.com/nurgeldiserikbay/house-builder-docs/actions/runs/46360673886 success. Синхронизированы наборы test IDs REQUIREMENTS/TRACEABILITY; remote-only CAT-T07/08 перенесены в FR-27; добавлен контроль идентичности наборов. Созданы HANDOFF и OPEN_DECISIONS, обновлены CLAUDE и delivery gates. Все девять текстовых проходов завершены; исходный строгий score 40/60 сохранён до принятия критериев и evidence. Новый CI pending. Не утверждается отсутствие всех возможных противоречий, реализация или production readiness.
