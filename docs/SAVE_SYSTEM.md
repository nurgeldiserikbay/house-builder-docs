# Сохранения и миграции — v0.5
## SAVE-01 Принципы
Локальный снимок — авторитетное состояние одиночного мира: WorldState, module states, inventory, wallets, quest states, catalog lock, revision, applied command/reward IDs и необходимая история. Mesh, colliders, thumbnails и навигация — производные. Настройки пользователя и кэш отдельно. Creative/Progression — отдельные проекты с неизменяемым modeId. Не считать локальный файл защищённым от намеренного владельца устройства.
## SAVE-02 Формат
SaveEnvelope: magic, formatVersion, worldId, modeId, revision, createdAt, updatedAt, appVersion, payloadLength, checksum, payloadEncoding, payload. CatalogLock и moduleManifest находятся только в payload WorldState. Для прототипа payload — base64 UTF-8 JSON, checksum SHA-256 декодированных байтов; см. DATA_CONTRACTS. Формат требует S3 benchmark. В MVP предлагается versioned JSON UTF-8 с каноническим порядком и ограничениями размера/глубины; бинарный формат после измерений. Сериализация сохраняет int64 без потери точности; неизвестные компоненты/поля хранятся в исходном представлении. Контрольная сумма обнаруживает случайное повреждение, не доказывает подлинность. Время UTC для метаданных, игровой clock отдельно; не использовать системное время как доверенный источник наград.
## SAVE-03 Commit protocol
Один writer на worldId; expectedRevision защищает от конфликтов. Применить команду к staging state, проверить инварианты, сериализовать в файл temp в той же файловой системе, flush до доступной гарантии платформы, проверить чтение/длину/checksum, заменить committed slot атомарно доступным механизмом, сохранить предыдущую валидную копию. Публиковать новую ревизию только после успешного durable commit. При отсутствии надёжного atomic replace использовать два слота A/B и проверяемый commit marker; восстановление выбирает только полностью committed generation. Порядок flush/rename и crash guarantees проверить на Android/iOS; не обещать fsync semantics без тестов. Доказанный отказ до commit сохраняет прежний мир и баланс; неизвестный outcome блокирует writer до recovery (TX-09).
## SAVE-04 Производительность
Первый прототип измеряет полное сохранение каждой подтверждённой команды. При превышении бюджета перейти к durable append-only journal + checkpoints с commit marker и replay. Нельзя считать debounce autosave эквивалентом durability: preview и незавершённые drag не сохраняются, подтверждённые изменения не теряются по контракту. Compaction сохраняет актуальные dedup/reward records и необходимые undo entries. UI не блокируется синхронной сериализацией на главном потоке; результат публикуется согласованно.
## SAVE-05 Загрузка и восстановление
Проверить envelope, лимиты, checksum, supported schema, registry, catalog dependencies, затем deserialize и validate world invariants. Если primary повреждён — предложить предыдущий committed backup с указанием ревизии; не перезаписывать повреждённый файл молча. Если обе копии повреждены — безопасный экран recovery/export, новый проект только по явному выбору. Более новая неизвестная версия — read-only или отказ без записи. Отсутствующий пакет — placeholder и сохранение unknown state; неизвестная обязательная геометрия блокирует редактирование затронутой зоны. Дерево производных данных перестраивается после загрузки.
## SAVE-06 Миграции
MigrationRegistry: scope, fromVersion, toVersion, deterministic migration function, validation. Цепочка последовательна, зависимости модулей разрешены до миграции. Создать backup оригинала; работать над копией; мигрировать schema/world, затем component/module payloads в определённом порядке, затем catalog references только по явной карте; проверить все ссылки и инварианты; commit новый snapshot; оригинал сохранить. Ошибка оставляет исходник без изменений. Миграции не вызывают награды, сеть или произвольные скрипты. Повтор запуска на новой версии — no-op. Downgrade не поддерживается без явной проверенной обратной миграции.
## SAVE-07 Версии контента
Сохранение pinning exact definition versions и pack hashes. Новый каталог не подменяет модели/коллизии старых домов без миграции. Migration remap semantic slots/surface keys проверяется как обычная перестройка; конфликт требует решения пользователя или read-only. Пакеты, необходимые для восстановления, не удаляются из кэша без предупреждения и доступного источника. Экспорт сохранения не включает защищённые ассеты и не переносит права покупки.
## SAVE-08 Экспорт и импорт
Экспорт локального проекта с версией, checksum и manifest; импорт как недоверенные данные с размерными лимитами, валидацией схемы, ссылок, компонентов и mode. Создать новый worldId при копировании, не объединять кошельки и не доверять premium entitlements. Импорт Creative blueprint в Progression — платная обычная команда, не импорт валюты. Будущие публичные шаблоны используют отдельный формат без балансов, персональных данных и кода.
## SAVE-09 Cloud (позднее)
CloudRecord: worldId, ownerId, serverRevision, parentRevision, snapshotHash. Upload compare-and-swap; при конфликте сохранить обе версии и предложить выбор или копию. Не использовать last-write-wins для домов/кошельков. Автоматическое объединение только после отдельной модели совместных операций. Сервер проверяет ownership, quotas, schema и access; реальные покупки/соревновательные награды серверные, не импортируются из локального файла. Офлайн сессия может продолжать локальный проект; синхронизация не обязательна для MVP. Шифрование транспорта, токены и удаление аккаунта в SECURITY.
## SAVE-10 История и дедупликация
Undo/redo сохраняются в ограниченном журнале обратимых изменений; предлагаемый MVP лимит 50 подтверждённых действий, уточнить по RAM/disk. Reward claims сохраняются независимо от окна undo. Command dedup ограничен объявленным retention; сохраняется dedupFloorRevision по WORLD_MODEL. Неизвестный ID ниже порога отклоняется, известный ID проверяется по payload hash. Устаревший повтор требует нового preview/ID, не применяется молча. OrderInstance и личный кошелёк сохраняются одним durable root snapshot (ECO-08). После аварии journal replay не публикует повторно внешние награды. Revision монотонна даже после undo.
## Приёмка
SAVE-T01 round-trip сложного дома с вложенными объектами.
SAVE-T02 точное восстановление валюты, инвентаря и заданий.
SAVE-T03 crash before commit сохраняет предыдущую ревизию.
SAVE-T04 crash after commit восстанавливает новую ровно один раз.
SAVE-T05 disk full не списывает средства.
SAVE-T06 повреждённый primary -> valid backup.
SAVE-T07 обе копии повреждены -> recovery без перезаписи.
SAVE-T08 unknown future version не изменяется.
SAVE-T09 unknown component round-trip сохраняет payload.
SAVE-T10 миграция v1->v2 сохраняет IDs и отделку.
SAVE-T11 сбой миграции сохраняет оригинал.
SAVE-T12 отсутствующий pack не уничтожает дом.
SAVE-T13 stale projection перестраивается.
SAVE-T14 импорт hostile oversized data отклонён.
SAVE-T15 импорт не переносит premium entitlement.
SAVE-T16 конфликт cloud revision сохраняет обе версии (future).
SAVE-T17 compaction сохраняет reward dedup.
SAVE-T18 undo после перезапуска эквивалентен исходному контракту.
SAVE-T19 simultaneous writer отклонён.
SAVE-T20 performance/crash test на целевом устройстве.
## Открыто
Фактические гарантии файловой системы Unity target platforms, JSON codec/IL2CPP, retention и размер журнала, ключи подписи для серверных артефактов, cloud provider. Требуется crash injection prototype; тесты пока не выполнены.

## SAVE-11 A/B recovery protocol (кандидат S3)
Generation uint64 монотонна для каждого durable write, включая миграцию без изменения gameplay revision. Два payload slots A/B и два независимых marker records, каждый содержит worldId, generation, revision, slot, SHA-256 точных bytes envelope. Записать неактивный slot, flush и validate readback; затем опубликовать marker в неактивную marker запись доступным атомарным способом, flush согласно проверенной платформенной гарантии. Старый активный slot/marker не менять до подтверждения нового marker. Не считать temp или slot без соответствующего committed marker сохранением. Marker record также защищается integrity framing (формат framing требует S3). Проверить marker/world identity, generation uniqueness, envelope hash, envelope integrity, schema и domain. Выбрать максимальную valid committed generation; если более новый валидный marker указывает на повреждённый slot, показать recovery с предыдущей копией, не писать автоматически. Неизвестная новая версия не означает повреждение и не вызывает автоматический downgrade. При двух невалидных markers не угадывать по timestamp, сохранить исходные bytes для recovery. После принятия backup запись использует generation выше всех известных валидных markers; явно показать потерю более новой revision. Реальная durability требует crash injection на Android; reference checker проверяет только модель выбора.
## SAVE-12 Копирование и импорт
Full project import создаёт новый local project identity и сохраняет mode, soft balance, reward history, pinned refs и immutable state только внутри новой копии. В MVP нет обмена между проектами и нет доверия к локальному балансу. Remap всех project/scope/account/entity/instance/claim/command/history IDs через зарегистрированный typed visitor; неизвестный payload, который нельзя безопасно remap, блокирует writable import (допустим read-only просмотр оригинала). Нельзя рекурсивно заменять любые похожие на UUID строки. Preserve reward semantic keys и связи claims; не сбрасывать claims из-за нового root ID. Проверить ledger, history, order scopes и dedup receipts. Импорт не переносит premium права. Неполный remap не публикуется; исходный файл неизменён. Blueprint import отдельно и не содержит валюту/историю. Project deletion/export выполняются под lifecycle lock и не конкурируют с writer.
SAVE-T21 staged slot без marker игнорируется.
SAVE-T22 torn marker сохраняет предыдущую подтверждённую generation.
SAVE-T23 новый marker и повреждённый slot требуют явного recovery.
SAVE-T24 migration с той же revision имеет новую generation.
SAVE-T25 копия проекта сохраняет reward history и remap refs, не переносит premium.
SAVE-T26 неизвестный обязательный remap блокирует writable import без потери исходника.
