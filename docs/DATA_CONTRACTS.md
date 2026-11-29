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
Схемы предварительные. WorldState, SaveEnvelope, PackManifest, геометрические payloads и fixtures будут добавлены следующим пакетом. Выбор десятичных строк для 64-bit значений — предлагаемое уточнение, требующее синхронизации WORLD_MODEL/SAVE_SYSTEM и проверки codec на IL2CPP.
