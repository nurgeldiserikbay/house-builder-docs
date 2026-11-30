# Форматы данных — проект v1.0
## Общие правила
JSON Schema Draft 2020-12. Схемы в schemas/ — минимальный транспортный контракт для прототипов, не полный production save. Стабильные UUID lowercase, namespaced type IDs, immutable definition versions. Ревизии uint64 и координаты/денежные значения int64 кодируются десятичными строками для переносимости (не JSON number); проверка диапазона и каноничности обязательна в домене. Неизвестные payload сохраняются без преобразования. JSON duplicate keys отклонять до schema validation; неизвестные верхнеуровневые поля envelope требуют миграции, payload расширяется компонентным registry.
## Слои проверки
1. Ограничение байтов, глубины, количества элементов, UTF-8 и duplicate keys.
2. JSON Schema для envelope и структур.
3. Registry проверяет typeId/version и отдельную схему payload.
4. Domain invariants: ID, ссылки, topology, bounds, ownership, checked arithmetic.
5. Atomic commit и revision check.
Schema validation не заменяет шаги 3–5.
## Command
commandId, actorId, typeId, payloadVersion, expectedRevision, issuedRevision, payload. Preview не изменяет состояние. Повтор commandId с тем же каноническим payload возвращает прежний результат при допустимом retention; другой payload — conflict. Старый неизвестный ID ниже dedupFloorRevision — COMMAND_EXPIRED.
## Definition
id/version/schemaVersion, kindId, categoryId, localizationKey, components, assetRefs. Компоненты имеют typeId/schemaVersion/payload. Registry определяет обязательность, совместимость и возможности. Полные geometry/collision/price fields будут в профильных схемах. Нельзя активировать определение только потому, что envelope валиден.
## Module manifest
moduleId, version, coreApiRange, requiredModules, optionalModules, componentTypes, commandTypes. Версии и диапазоны проверяются domain resolver. Код поставляется только в приложении. Дубликаты, циклы, несовместимости запрещены.
## Совместимость
Схемы v1 неизменяемы после принятия; новая версия публикуется новым файлом. Миграции детерминированы, unknown payload round-trip, резервное копирование. Не использовать удалённый $ref при runtime validation; локальный allowlisted schema registry.
## Статус
Схемы предварительные. WorldEntity, WorldState, SaveEnvelope, PackManifest и первые fixtures добавлены. Профильные payload schemas, ledger/quest/history, полноценные domain validators остаются открытыми. Выбор десятичных строк для 64-bit значений — предлагаемое уточнение, требующее синхронизации WORLD_MODEL/SAVE_SYSTEM и проверки codec на IL2CPP.

## WorldState / project aggregate
WorldState содержит scene личного дома и вложенные order scenes с отдельными budget/wallets. Scene.worldId равен ID корня для личного дома и отдельному ID для заказа. Entity.ownerId — единственная ссылка владения; обратные коллекции derived. Для объектов position/rotation/scale локальны относительно attachment host, при отсутствии host — относительно level либо property. Terrain отдельная сущность, chunks принадлежат terrain. Extension entity сохраняет незнакомый type/version/payload; неизвестные обязательные возможности fail closed. Границы массива — транспортные защитные максимумы, игровые лимиты ниже. Domain validator проверяет тип владельца, ссылки, UUID uniqueness, диапазоны i64/u64, topology, ledger и режим. Схема не гарантирует эти свойства.
## SaveEnvelope
Внешний envelope содержит base64 UTF-8 JSON payload. payloadLength — длина декодированных байтов, checksum — SHA-256 этих же байтов (lowercase hex). Проверить лимит до выделения памяти, строгий base64, checksum, UTF-8, duplicate keys, world schema и совпадение worldId/revision/modeId. CatalogLock и moduleManifest только внутри WorldState, не дублируются. Это предварительный переносимый формат прототипа; base64 overhead измерить в S3, при необходимости отдельный бинарный контейнер через formatVersion.
## PackManifest
Встроенный пакет может не иметь signatureRef; удалённый обязан иметь проверяемую подпись и доверенный внешний provenance согласно SECURITY. artifactKey — логический ключ, не URL или путь. Схема проверяет форму, resolver проверяет версии, hashes, лицензии и platform compatibility. Подпись canonical manifest требует отдельного решения перед R9.
## Проверка
python -m pip install -r tools/requirements-contracts.txt; python tools/validate_contracts.py. CI запускает эту проверку на push/PR. Domain-invalid fixture специально проходит JSON Schema; отдельный доменный тест обязателен в R2. CI результат не заявляется до просмотра запуска.
