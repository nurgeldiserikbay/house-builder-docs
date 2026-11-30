# Placement, attachments and interactions — v0.3
## PL-01 Типы размещения
Floor, wall, ceiling, terrain, tabletop, shelf, socket, free-volume. Definition задаёт allowedTags, anchor/pivot, footprint, collision proxies, snap increment, allowed rotations/scales, required clearance, indoor/outdoor rules, capabilities. SurfaceProvider выдаёт semantic key, локальный frame, boundary polygon, normal, tags, допустимые нагрузки (игровые). SurfaceRef по WORLD_MODEL. Точки крепления ёлочных игрушек, розетки и слоты мебели используют те же контракты.
## PL-02 Preview и commit
Raycast по видимым разрешённым поверхностям -> candidate frame -> snap/rotation -> broadphase spatial index -> narrowphase collision -> boundary/support/clearance checks -> dependency/economy checks -> preview. Preview ghost не добавляется в авторитетный мир, не списывает средства, не участвует в обычных коллизиях. UI показывает валидность цветом и текстовой причиной. Commit повторно проверяет revision, фактические параметры и стоимость. Недоступная поверхность или устаревшая проекция блокируют операцию. Свободное размещение отключает snap, но не правила.
## PL-03 Коллизии
Broadphase AABB, narrowphase OBB/convex proxy или специализированная форма. Матрица слоёв: structure, solid furniture, decoration, clearance, trigger. Контакт с опорной поверхностью разрешён, проникновение — нет; заданная толщина допустимого контакта калибруется в мм. Исключать self из проверки перемещения, но проверять всю перемещаемую группу против внешних объектов и новых ограничений. Непроходимость дверей и интеракций проверять отдельными clearance volumes. Ковры/покрытия используют явно разрешённые overlap tags, не глобальный ignore.
## PL-04 Вложенные крепления
Attachment хранится как SurfaceRef (providerEntityId, semanticSurfaceKey, localAnchor); orientation хранится в Object.rotation, не дублируется в attachment. Один parent на экземпляр; DAG без циклов. Перемещение родителя сохраняет локальные трансформации потомков, пересчитывает world bounds и проверяет всю группу атомарно. Масштабирование разрешено только при совместимости детей и поверхностей. При исчезновении поверхности использовать явный remap; если не найден — перенос на склад или отмена. Глубина вложенности предварительно ограничена 16 для прототипа. Декор на полке можно переместить отдельно, не меняя parent. Copy создаёт новые IDs и remap внутренних связей, не копирует уникальные entitlements и не создаёт бесплатные предметы в progression.
## PL-05 Инвентарь
Операции PurchaseToInventory, PurchaseAndPlace, PlaceOwned, Move, ReturnToInventory, Sell, Duplicate. Цена и доступность берутся из каталога; клиентская UI цена не авторитетна. PurchaseAndPlace атомарна; при коллизии деньги не списываются. Return сохраняет instance ID и состояние, обработка вложенных детей явная. Sell подтверждает состав и сумму; нельзя продавать зависимую группу без согласия. Undo использует TRANSACTION_MODEL.
## PL-06 Взаимодействия
ActionDescriptor из MODULE_SYSTEM: actionId, target capability, preconditions, resource cost, duration, cancellation, result command, localization, presentation hint. Query не меняет мир; Invoke повторно проверяет условия. Например ToggleLight — изменение состояния Lighting; OpenDoor — переключение с проверкой препятствий; WaterPlant — Gardening, когда установлен модуль. Анимация отражает состояние, не является источником истины. Длительные действия используют игровые ticks и reservations, exactly-once результат в пределах сохранённой транзакции. Отсутствующий модуль скрывает недоступные действия и сохраняет данные. Пользовательские пакеты не содержат исполняемых скриптов.
## PL-07 UX
Tap selection, drag ghost, поворот, переключение snap, подтверждение/отмена, multi-select, move to inventory, undo. Камера не изменяет world state. При перекрывающихся кандидатах выбор по глубине и стабильному порядку ID; пользователь может переключить целевой объект. На мобильном экране жест камеры не должен случайно подтверждать покупку.
## PL-08 Приёмка
PL-T01 диван на полу и запрет внутри стены.
PL-T02 картина на стене, отказ без host.
PL-T03 стол с вазой перемещается вместе.
PL-T04 вложенный декор и запрет циклов.
PL-T05 перемещение группы с коллизией дочернего предмета отклонено.
PL-T06 resize parent с исчезнувшим слотом требует remap.
PL-T07 ковёр под диваном допустим только по матрице правил.
PL-T08 дверной clearance не блокируется мебелью.
PL-T09 покупка и размещение с недостатком средств атомарно отклонены.
PL-T10 перенос на склад и восстановление сохраняют ID и варианты.
PL-T11 duplicate в progression списывает цену.
PL-T12 действие отсутствующего модуля недоступно, состояние сохраняется.
PL-T13 отмена длительного действия освобождает резервы.
PL-T14 устаревший ghost не коммитится.
PL-T15 сохранение и загрузка вложенной группы.
## Открыто
Точные collision tolerances, UX жестов, правила сложных поверхностей и лимиты производительности проверяются прототипом. 

## PL-09 Канонический transform и перенос
При наличии attachment position равна localAnchor, rotation задана в локальном frame host; валидатор отклоняет несовпадение, изменение обоих полей атомарно. Без attachment position/rotation локальны относительно level или property. SurfaceProvider определяет frame и единицы; scale равномерный, положительный, проверяется по definition. Нельзя применять world transform дважды. При перемещении группы сохраняются ID, локальные transforms и индивидуальное состояние; narrowphase проверяет также внутренние пары, если меняется масштаб или относительная геометрия. Разрешённый контакт с host не разрешает проникновение через него. Overlap policy симметрична; неизвестная пара слоёв блокирует размещение. Return группы хранит внутренние attachments как ссылки между inventory instances, отделяя корень от world host; PlaceOwned восстанавливает группу целиком либо отклоняет, не оставляет потерянных детей. Не смешивать group entry с fungible stack. Формат групп требует отдельного inventory codec до IMP-22.
PL-T16 placement frame round-trip при повороте и перемещении host.
PL-T17 mismatch position/localAnchor отклонён.
PL-T18 возврат вложенной группы и повторное размещение сохраняют IDs, связи и варианты.
PL-T19 неизвестная collision pair и недопустимое внутреннее пересечение отклонены.
