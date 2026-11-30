# История и миграции — v1.3 draft
## ChangeSet
Схема change-set содержит scopeId/ownerModuleId/collectionId/recordId и before/after. Null означает отсутствие записи; обе стороны null запрещены. Registry определяет codec и validator коллекции. Одна запись на составной ключ; одинаковые стороны no-op. Before должен совпадать с текущим авторитетным состоянием. Все изменения и итоговые инварианты проверяются на staging snapshot до durable commit. UI не передаёт change set; произвольные JSON paths, reflection и замена root через историю запрещены.
## History
HistoryEntry содержит original command, committed revision, reversible change set и optional original quote. История — часть той же транзакции. Undo/redo проверяет вершину стека и применимость изменений; новая revision. Не восстанавливать старый ledger: компенсация новой проводкой по фактической исходной стоимости. Reward claims, external entitlements, appliedCommands не обратимы. Registry явно разрешает reversible collections; неизвестная блокирует undo без потери данных. Новая обычная операция очищает redo после commit. Scope заказа изолирован внутри project root.
## Migration
Проверить envelope integrity, выбрать цепочку formatVersion/schemaVersion, сделать backup, преобразовать копию, проверить refs, components, history, reward ledger, catalog pinning, затем durable commit. Миграции не исполняют gameplay commands и не выдают награды. Неизвестный обязательный payload блокирует опасное изменение. Если история не мигрируется без потери смысла, предложить явную очистку истории с backup; ledger и reward claims сохраняются. Повтор миграции на target version — no-op.
## Проверки
tools/save_integrity_fixtures.py создаёт шесть детерминированных векторов: валидный envelope, отсутствие checksum, неверные checksum/revision/length, некорректный base64. Проверяется декодированный payload и совпадение метаданных. Это не испытание atomic file replacement. Генератор и validator независимы по структуре, но используют одну стандартную библиотеку SHA-256; нужен независимый golden hash vector в будущем.
## Приёмка
HIST-T01 duplicate record keys rejected.
HIST-T02 stale before rejected atomically.
HIST-T03 undo preserves reward claims and adds compensation.
HIST-T04 redo rejects invalid stack head.
HIST-T05 unknown collection fails closed.
HIST-T06 save/reload preserves history identity.
MIG-T01 migration deterministic and idempotent on target.
MIG-T02 failed migration preserves original bytes.
MIG-T03 unknown optional component payload retained.
MIG-T04 incompatible history requires explicit recovery decision.
## Открыто
Строгие схемы payload коллекций, C# coordinator, migration golden pair реальной предыдущей версии, crash injection, canonical command hashes. Схемы v1 проектные до первого утверждённого релиза; затем изменение требует новой версии. Тесты доменной истории и миграции пока planned.
