# World model — спецификация v0.2
## WM-01 Источник истины
Снимок WorldState содержит worldId, schemaVersion, revision (uint64), catalogLock, properties, inventory, wallets, moduleStates. Все ссылки — стабильные UUID, определения — namespaced IDs с закреплённой версией. ID не переиспользуются; порядок коллекций при сериализации детерминирован. Unity GameObject, mesh, collider, spatial index, navigation и room topology — производные данные, не сохраняемые как источник истины.
## WM-02 Сущности и владение
| Тип | Владелец | Основные поля |
|---|---|---|
| Property | World | origin, boundaryPolygon, terrainId |
| Building | Property | localOrigin, levelIds |
| Level | Building | elevationMm, heightMm |
| Foundation | Building | polygon, thicknessMm, elevationMm, definitionRef |
| WallNode | Level | xMm, zMm |
| WallSegment | Level | startNodeId, endNodeId, thicknessMm, heightMm, definitionRef |
| Opening | WallSegment | offsetMm, widthMm, sillMm, heightMm, definitionRef |
| Slab | Level | polygon, holes, thicknessMm, elevationMm, role, definitionRef |
| Roof | Building | footprint, parameters, definitionRef |
| Object | Property | definitionRef, levelId optional, attachment, components |
| RoomMetadata | Level | regionAnchor, label, usage, finishRefs |
| TerrainChunk | Property | chunkCoord, elevationSamples, materialLayers |
| InventoryEntry | Inventory | definitionRef, instanceId optional, quantity, state |
Ссылки на владельцев обязательны; индексы детей производные. Все изменения через команды, прямой записи из UI нет. Один объект находится либо в мире, либо в инвентаре; перемещение сохраняет ID. Стек только для взаимозаменяемых экземпляров без индивидуального состояния.
## WM-03 Координаты
Правосторонняя доменная система: X вправо/восток, Y вверх, Z к югу; адаптер Unity отражает Z (x,y,-z), преобразует ориентации через матрицу базиса и меняет winding треугольников при необходимости. Географические координаты не используются. Топология хранится в миллиметрах, signed int64; промежуточные вычисления с контролем переполнения, точные предикаты для пересечений. Snap по умолчанию 250 мм, не ограничение формата. Свободное размещение: локальная позиция в мм, нормализованный quaternion с каноническим знаком и конечными значениями; масштаб только в диапазоне определения. Мировое преобразование вычисляется по цепочке property/building/level/host. Геометрические лимиты задаются профилем игры и проверяются до вычислений.
## WM-04 Поверхности и ссылки
SurfaceRef = providerEntityId + semanticSurfaceKey + localAnchor. Ключ стабилен при изменении размера, но не гарантирован при разделении элемента. RemapPlan явно описывает old -> new surface и преобразование якоря, либо отсутствие соответствия. При неоднозначности preview требует решения игрока: переместить, вернуть в инвентарь, отменить. Удаление никогда не оставляет висячих ссылок. Циклы attachment запрещены. Окна и двери — структурные дети стены, не обычная мебель.
## WM-05 Комнаты
Комнаты — производные замкнутые области графа стен. RoomMetadata сохраняет пользовательское назначение и ссылки на покрытия; авторитетные покрытия хранятся только в FinishAssignment. При перестройке сопоставление по перекрытию площадей, затем стабильный порядок ID; при split дочерняя область с максимальным перекрытием наследует ID и метаданные, остальные получают новые ID и копию назначения; при merge доминирующая область сохраняет ID, конфликт отделки показывается в preview. Удалённые метаданные входят в обратимый change set. Геометрическое назначение комнаты автоматически не определяется.
## WM-06 Транзакция
CommandEnvelope: commandId, actorId, expectedRevision, typeId, payloadVersion, payload. Preview возвращает proposedChanges, errors, warnings, cost, affectedIds, revision. Commit повторно проверяет исходную ревизию и выполняет change set атомарно; успешная операция увеличивает revision один раз. Ошибка не меняет баланс, мир, историю. Повтор того же commandId с тем же payload возвращает прежний результат в пределах сохранённого журнала; с другим payload — конфликт. CommandEnvelope дополнительно несёт issuedRevision. После compaction хранится монотонный dedupFloorRevision: неизвестная команда с issuedRevision ниже порога отклоняется как COMMAND_EXPIRED; известный ID проверяется по сохранённому payload hash. Новый preview создаёт новый ID. Устойчивость этой схемы проверяется при crash/replay. События содержат revision и eventId; подписчики дедуплицируют.
## WM-07 Инварианты
- Уникальность ID и существование всех обязательных ссылок.
- Отсутствие циклов владения, креплений и обязательных зависимостей.
- Нет NaN/Infinity, отрицательных количеств и балансов.
- Границы участка, уровень, геометрия и опоры валидны согласно активному профилю.
- Производные данные можно пересоздать из снимка без изменения его авторитетного состояния.
- Неизвестный обязательный компонент блокирует редактирование затронутой сущности; исходные данные сохраняются.
## WM-08 Проверки
WM-T01 round-trip с вложенным декором; WM-T02 два здания на разных уровнях; WM-T03 split/merge с покрытием и undo; WM-T04 удаление опоры с выбором переноса; WM-T05 конфликт revision; WM-T06 повтор команды; WM-T07 битые ссылки/циклы; WM-T08 неизвестный компонент; WM-T09 преобразование координат Unity; WM-T10 повторная генерация индексов без изменения snapshot.
## Открытые вопросы
Формат бинарного/JSON хранения, пределы участка и глубины креплений, точные алгоритмы пересечения и кривых, сохранение истории между сессиями, профиль устройств. Требуют ADR и прототипа; не объявлены проверенными.

## Транспортный профиль
См. DATA_CONTRACTS и world-state/world-entity schemas. 64-bit поля передаются десятичными строками. Scene и вложенные order scenes принадлежат одному project root; ownership хранится ownerId, обратные levelIds — индексы. Формат предварительный, требует проверки S2/S3.

## WM-09 Идентичность и scope
Entity IDs уникальны в project root, включая order scenes и inventory instances; root и каждый order scene имеют разные scope IDs, кроме личной scene.worldId == root.worldId. Ссылки геометрии/attachment не пересекают scene boundary. Order submit — явно разрешённая cross-scope операция внутри root. ID новых сущностей детерминированно выводится из commandId + стабильного allocation key (namespace UUID и byte encoding утвердить в S2), не из порядка обхода Dictionary. Split сохраняет ID исходного сегмента для части, содержащей исходное начало; остальные получают новые IDs. Room metadata наследуется по максимальному перекрытию и стабильному tie-break, FinishAssignment remap выполняется отдельно. Не использовать mesh index как identity. Повторный preview той же команды на том же snapshot возвращает те же ID.
WM-T11 повторный planner создаёт идентичные IDs и change set.
WM-T12 cross-scene attachment и duplicate entity IDs отклоняются.
WM-T13 split сохраняет исходный ID на части с исходным началом; remap не оставляет dangling refs.
