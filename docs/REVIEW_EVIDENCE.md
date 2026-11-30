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
