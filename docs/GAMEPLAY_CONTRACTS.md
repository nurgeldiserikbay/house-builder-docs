# Gameplay contracts — проект v1.2
## Границы
Схемы gameplay-command, economy-quote, ledger-entry, quest-state формализуют 18 команд. Они дополняют command-envelope, не заменяют доменные правила. PreviewToken из CORE_INTERFACES связывает revision, canonical command digest, quote и подтверждения. Quote не передаётся как доверенная цена в payload. Серверная авторитетность для реальных покупок — отдельный этап.
## Экономика
Quote.total равен checked sum(lines.amount); в MVP одна валюта и только неотрицательные суммы расходов. Возвраты и награды оформляются отдельными reason IDs и ledger entries, не отрицательными quote. Quote связывается с hash полного канонического command envelope и catalog lock; правило канонизации требует golden vectors. Ledger delta signed int64 string, ненулевой; entryId уникален, transactionId группирует проводки, accountId определяет кошелёк. Остаток = opening balance + сумма проводок после checkpoint. Начальный grant также проводка; checkpoint и compaction нельзя применять без проверяемого сохранения суммы и reward dedup.
## Покупка и размещение
PurchaseToInventory выдаёт quantity при допустимом ассортименте. PurchaseAndPlace покупает ровно один предмет и размещает его атомарно. PlaceOwned потребляет один экземпляр/единицу из entry; индивидуальное состояние и instanceId сохраняются, для стека новый ID выводится из commandId. Sell работает со складом; продажа размещённого объекта требует предварительного Return или будущего batch. Duplicate не копирует entitlement и проверяет цену группы. includeAttached=false при Return не разрешает потерю детей: зависимость блокирует операцию или требует явного remap. Move переносит всю группу и валидирует каждый footprint. Position локальна относительно attachment host, level либо property; обязательное совпадение owner/property/level проверяет домен.
## Ремонт
ApplyFinish меняет всю указанную поверхность, при наличии регионов показывает полную замену в preview. ApplyRoomFinish проверяет существующий room metadata ID, актуальную топологию и теги; одна транзакция и quote. RemoveFinish не выдаёт автоматический денежный возврат; undo отдельная команда. Площадь берётся из доменной геометрии, не mesh. MaterialDefinitionRef закрепляет версию.
## Задания и заказы
QuestState содержит уникальный экземпляр и scopeInstanceId; claimed требует существующий rewardClaimId, остальные состояния не могут самовольно ссылаться на новый claim. Claim проверяет pinned definition, committed progress и уникальный ключ projectId+scopeInstanceId+questId+cycleId. SubmitOrder проверяет revision заказа внутри root revision; reward claim и закрытие заказа атомарны в project snapshot. MVP order scene требует явной локальной ревизии; синхронизация world-state schema добавлена. Никаких реальных платежей через эти команды.
## История
Undo/Redo принимают ID записи, но domain проверяет, что она является допустимой вершиной соответствующего стека и зависимые изменения разрешимы. Не принимать before/after state от UI. HistoryEntry содержит ID, original commandId, typed reversible changes и фактическую стоимость; схема change set описана в HISTORY_AND_MIGRATIONS. Reward claims не откатываются. Новая операция очищает redo после успешного commit.
## Приёмка
GP-T01 purchase invalid quantity schema rejection.
GP-T02 quote sum mismatch rejected by domain.
GP-T03 ledger overflow and duplicate entry rejected.
GP-T04 return attached objects without resolution rejected.
GP-T05 move group collision leaves all objects unchanged.
GP-T06 whole-room finish atomic and priced by canonical area.
GP-T07 claimed quest cannot issue another reward.
GP-T08 stale order revision rejects submission.
GP-T09 undo/redo invalid stack entry rejected.
GP-T10 save/reload preserves ledger, order and quest identity.
JSON fixtures проверяют транспортную форму; GP-T02–10 требуют domain implementation и не объявляются пройденными.

## Двор и мебельная отделка
Дополнительно ReplaceMaterialSlot, PaintGround, BuildPath, BuildFence: payloads в gameplay-command, правила PL/MAT/LAND. Они не входят автоматически в batch allowlist. Доменный registry проверяет geometry, footprint, surface compatibility и pinned definition. Ground region и path/fence extension payload codecs остаются задачей IMP-27.

## Согласование состояния
Inventory/wallet/taxonomy schemas и world-state уточнены. Unlocks — отдельная коллекция root, sourceClaimId optional только для стартового grant; scope и entitlement проверяются доменом. Quest-state schema требует rewardClaimId только для claimed. AppliedCommands receipt содержит actorId/projectId; payloadHash означает digest всего canonical envelope, не только payload. Quote остаётся expense-only; Sell credit preview использует отдельный typed result (схема ещё открыта). Acquisition cost в world object хранится в registered economy component, переносится в inventory member; точный codec требуется до IMP-23.
