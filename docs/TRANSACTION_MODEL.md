# Транзакции и история — рабочий проект v0.1
Цель: единая операция редактирования дома, экономики и инвентаря.
## Pipeline
Input -> normalize -> preview -> structural/placement/economy rules -> confirm -> lock world revision -> replan -> apply to staging state -> validate invariants -> durable snapshot/journal -> publish committed revision -> rebuild projections.
Одна команда или batch имеют один change set. Никаких внешних необратимых действий внутри транзакции. При ошибке записи результат не публикуется; восстановление после сбоя выбирает последний целостный committed snapshot.
## Undo/redo
История содержит before/after values, IDs, dependencies, actual charged cost, commandId, revision. Undo является новой транзакцией, не откатом номера revision. Агрегат транзакции — весь project root, включая вложенные состояния заказов, личный кошелёк, inventory и reward ledger; атомарность между независимыми project files не обещается. В creative режиме без валюты; в progression возврат только обратимых строительных расходов при отсутствии последующих зависимых действий. Не отменяются IAP, внешние награды и уже использованные ресурсы. Нельзя получить повторную награду через undo/redo. Новая команда очищает redo-ветку. Перенос на склад и продажа — разные команды.
## Сценарии
- Покупка дивана + размещение: недостаточно средств или коллизия => без списания и без предмета.
- Удаление стены: зависимые окна и декор перечислены в preview; явный выбор обработки; единая операция.
- Изменение комнаты: метаданные, покрытия, поверхности и ссылки входят в change set.
- Сбой генерации mesh: авторитетное состояние не откатывается автоматически; проекция помечается dirty, повторяется, UI блокирует затронутые инструменты до корректного отображения.
- Устаревший preview: конфликт revision, новое подтверждение при изменении стоимости.
## Тесты
TX-T01 недостаток средств; TX-T02 сбой записи; TX-T03 дублирование commandId; TX-T04 конфликт ревизии; TX-T05 undo/redo с валютой; TX-T06 сбой подписчика; TX-T07 batch rollback; TX-T08 потеря питания при сохранении.
## Открыто
Выбор механизма долговечности и размера журнала; политика возвратов, наград и хранения undo между сессиями. Требуется детальная спецификация экономики и persistence.

## TX-09 Нормативный порядок commit
1. Проверить размер и формат envelope, actor/project scope и canonical command digest. Один writer на project root.
2. Найти commandId в durable dedup до проверки expectedRevision: известный ID и тот же digest возвращает сохранённый receipt, даже если текущая ревизия выше; другой digest — COMMAND_ID_CONFLICT. Не выдавать receipt другому actor/scope.
3. Для неизвестного ID проверить dedupFloorRevision <= issuedRevision <= expectedRevision и expectedRevision == currentRevision. Старый ID — COMMAND_EXPIRED, будущая issuedRevision — VALIDATION_FAILED, stale expectedRevision — REVISION_CONFLICT.
4. Replan на текущем snapshot; сравнить digest preview, quote, предупреждения и policy. Planner не генерирует случайные ID, время или цены из внешних источников. Проверить все доменные правила на proposed state.
5. Нормализовать change set. Если нет изменений, не повышать revision, не списывать средства, не очищать redo и не публиковать domain events; вернуть NO_CHANGES. No-op не получает durable receipt в MVP и не может при повторе превратиться в изменение на иной revision.
6. Для изменяющей команды добавить историю, ledger/rewards, dedup receipt и revision в один staged snapshot. Проверить диапазон uint64, исключить overflow.
7. Durable commit. При доказанном отказе сохранить прежнюю ревизию; при неизвестном результате остановить writer и восстановить marker/snapshot, сверить commandId. Не возвращать STORAGE_FAILED до установления outcome.
8. Публиковать immutable committed state и события только после durability. Сбой подписчика не отменяет commit; derived projections перестраиваются из snapshot. В MVP события не используются как единственное доказательство выдачи награды.
## TX-10 Batch
Batch — одна внешняя команда с одним commandId, expectedRevision, preview/quote и commit receipt. Child items содержат typeId/payloadVersion/payload, не собственные envelope/revision/actor. Планируются последовательно на staging state; итоговые structural invariants проверяются перед commit; промежуточные состояния не видны UI. Локальные preconditions каждого child проверяются при выполнении. В MVP запрещены nested batch, history undo/redo, claim и submit внутри batch; разрешённые операции задаёт registry allowlist. Ни один child не пишет storage и не публикует события. Ошибка любого child или итогового состояния отменяет весь batch.
## Дополнительные критерии
TX-T09 replay сохранённого commandId с исходной revision после последующих commit возвращает исходный receipt без новой проводки.
TX-T10 повтор ID с изменённым actor/type/payload/revision не выполняется.
TX-T11 неизвестный ID до dedup floor и future issuedRevision отклоняются.
TX-T12 no-op не повышает revision и не очищает redo.
TX-T13 неопределённый storage outcome блокирует writer до recovery; после recovery новая команда не дублирует результат.
TX-T14 batch child failure не оставляет ни одного изменения; nested batch отклоняется.
