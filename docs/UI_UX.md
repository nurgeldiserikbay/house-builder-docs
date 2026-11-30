# UI/UX строительного редактора — v0.6
## UX-01 Принципы
Мобильный интерфейс, минимум постоянных панелей, крупные интерактивные зоны, визуальные подсказки без лишнего текста. UI не владеет состоянием мира; отправляет команды и отображает immutable snapshot/preview. Предлагаемая ориентация landscape для редактора; портретная версия требует отдельного usability spike. Safe area, масштаб текста, контраст, отсутствие зависимости только от цвета.
## UX-02 Навигация
Start -> Project Gallery -> New Project / Load -> Editor. Settings и help доступны из gallery/editor. Editor: верхняя компактная строка проекта, валюта в Progression, undo/redo, save status; нижняя панель инструментов (Build, Renovate, Decor, Outdoor, Shop) из ToolDescriptor; контекстная панель выбранного объекта; режимы камеры отдельной компактной группой. Новые модули регистрируют категории, инструменты и действия; нет hardcoded enum всех будущих механик. Gallery показывает preview, режим, revision/date, состояние missing content, открыть/копировать/экспорт/удалить с подтверждением.
## UX-03 Камера
Plan: ортографическая сверху, pan/zoom, сетка, выделение узлов и стен. Orbit: перспективная либо ортографическая изометрия, вращение вокруг выбранной точки, pan/zoom, ограничения угла и минимальной дистанции. Cutaway: скрытие крыши и передних стен по текущему уровню и углу; скрытый объект не выбирается обычным raycast. Floors selector предусмотрен, но скрыт при одном уровне. Photo: отключить UI и сетку, выбрать ракурс и освещение; не менять мировой snapshot. First-person — позднее, использует тот же мир и коллизии.
## UX-04 Ввод и автомат состояний
Idle -> Selecting -> ToolActive -> Preview -> AwaitConfirmation -> Committing -> Result. Cancel из preview возвращает предыдущий инструмент без изменения мира. Committing блокирует повторное подтверждение, но не обязательно вращение камеры; при неудаче до durable commit восстановить preview или показать новую цену. После успешного commit при сбое projection показать Saved + RenderingRecovery, блокировать затронутые инструменты, предложить повторную генерацию; не повторять покупку. Только одна активная world-edit session. Tap выбирает; drag по ручке редактирует; drag по свободному экрану pan; pinch zoom; two-finger rotation после порога жеста. UI захватывает pointer до release; переход к multitouch отменяет незавершённый edit gesture. Ни один жест камеры не является подтверждением покупки. Доступны отдельные кнопки поворота и перемещения для пользователей, которым неудобны жесты.
## UX-05 Строительство
Выбор Build -> Wall -> указать начало -> конец -> ghost с длиной, ценой, snap и ошибками -> confirm. Продолжение цепочки стен опционально; каждая подтверждённая команда сохраняется. Openings: выбрать стену, позицию, вариант/размер, preview проёма. Floor/Roof: выбрать контур или auto suggestion, показать опоры и стоимость. Изменение стен: ручки endpoints, числовое поле длины при необходимости, визуализация зависимых комнат и предметов. Ошибка содержит причину и действие исправления, а не только красный цвет.
## UX-06 Размещение
Каталог -> карточка -> ghost в мире -> move/rotate/snap -> confirm. В Progression цена и итоговый баланс видны перед подтверждением. При выборе owned item показывать количество. Пересечение, недопустимая поверхность, отсутствие опоры, нехватка средств — разные сообщения. При перемещении стола с декором выделять всю группу; при удалении предложить склад/перестройку/отмену. Не удалять объекты по случайному swipe. Multi-select и duplicate проходят обычные проверки и quote.
## UX-07 Ремонт
Выбор поверхности подсвечивает конкретную сторону стены. Режим whole room показывает все включённые поверхности. Каталог материалов с thumbnail и вариантами, preview без списания, пипетка, стоимость по площади. При несовместимом покрытии объяснить тег/поверхность. Массовая операция подтверждается целиком.
## UX-08 Магазин и задания
Shop drawer не перекрывает весь дом при preview; поиск, категории, фильтры style/price/owned, избранное, размеры и совместимые поверхности. Асинхронная загрузка ассетов имеет progress, retry и cancel. Quest list показывает критерии, награду и состояние, без навязчивых таймеров. Заказ открывается отдельной сценой внутри текущего project root с заметной маркировкой бюджета; выход сохраняет его в том же durable snapshot. Claim reward идемпотентен; закрытие окна не теряет награду.
## UX-09 Ошибки и сохранение
Состояния: Saved, Saving, SaveFailed, ReadOnly, MissingContent, Recovery. Saved только после durable commit. SaveFailed: только при доказанном отказе прежняя ревизия остаётся авторитетной, retry с повторной проверкой; не обещать запись при ошибке. Устаревший preview — пересчитать и показать изменения. Recovery отображает доступные backup revisions и экспорт, не перезаписывает файлы автоматически. Опасные операции имеют явное подтверждение с перечнем последствий; системная кнопка back отменяет preview прежде выхода.
## UX-10 Визуальный и доступный интерфейс
Предварительные цели: touch targets минимум 48dp, масштаб текста до 150% без обрезания ключевых действий, контраст текста 4.5:1 для обычного размера, reduced motion, раздельные громкости, цвет+иконка+текст для ошибок. Использовать locale keys, формат чисел/единиц, fallback шрифты с кириллицей и казахскими символами; проверять длинные строки. Не требовать точного drag для всех действий: кнопки и числовые поля там, где нужны. Accessibility voice/screen reader проверить на выбранном Unity UI stack; не считать поддержку гарантированной.
## Приёмка
UX-T01 tap выделяет правильный объект, UI не пропускает pointer.
UX-T02 pinch/rotation не коммитят preview.
UX-T03 переход Plan/Orbit сохраняет выделение и мир.
UX-T04 скрытая стена не перехватывает выбор.
UX-T05 построение стены с явным подтверждением.
UX-T06 окно/дверь на неправильной стене объясняет отказ.
UX-T07 удаление опоры показывает зависимые предметы.
UX-T08 смена цены требует нового согласия.
UX-T09 отмена preview не меняет баланс.
UX-T10 save failure не показывает Saved.
UX-T11 missing content и recovery не уничтожают файл.
UX-T12 фото без UI и без изменения snapshot.
UX-T13 ru/en/kk, длинные строки, safe area.
UX-T14 крупные controls и текст 150%.
UX-T15 новый ToolDescriptor появляется без изменения навигации.
UX-T16 tutorial skip/replay и тест новичка.
## Открыто
UI Toolkit или uGUI, portrait/landscape, точные жесты, визуальные макеты, accessibility API. Цели проверяются прототипом на Android, не являются готовым интерфейсом.

## UX-11 Навигация и состояния редактора
Gallery: empty state -> New Project -> выбор режима -> пустой участок/blueprint -> preview условий -> создание -> Editor. Не запускать tutorial до durable bootstrap. При отмене создания не оставлять незавершённый проект в gallery. Editor: Build (foundation/wall/opening/slab/roof), Renovate (surface/room/material slot), Decor (place/move/return), Outdoor (paint/path/fence), Shop (catalog/inventory); меню проекта содержит orders/quests, photo, settings, help, export/exit. Категории и инструменты регистрируются descriptors; перечень — MVP profile, не hardcoded architecture. Отдельная сцена заказа имеет постоянный индикатор Order и её кошелёк; выход возвращает личную сцену, не смешивает undo scopes и покупки. Один active tool/preview, выбранная сущность привязана к committed ID. После split/remap обновить selection либо явно снять его.
## UX-12 Input arbitration and commit
| Событие | Idle/ToolActive | Preview | Committing/OutcomeUnknown |
|---|---|---|---|
| Tap world | Select/target | Update candidate | Не редактировать |
| Drag handle | Begin candidate | Update candidate | Не редактировать |
| Pinch/two fingers | Camera | Cancel unconfirmed drag, camera; keep stable preview only if valid | Camera при безопасной проекции |
| Confirm button | Неактивна | Commit only valid token, disable immediately | Неактивна |
| Back | Close panel/exit dialog | Cancel preview | Wait for outcome / recovery screen |
| Background | Save committed state | Discard transient gesture/preview | Recover receipt before allowing edits |
Confirm не привязывается к pointer release на world или camera gesture. Pointer capture UI до завершения жеста; изменение touch count сбрасывает незавершённый drag. Цена, warnings, affected entities и итоговый баланс входят в confirmation. При stale revision/quote показать новый preview и требовать повторного согласия. При unknown commit outcome статус Recovering, не SaveFailed, не повторять команду с новым ID. После recovery показать фактическую ревизию и receipt. Saved и RenderingRecovery могут сосуществовать; при устаревшем collider запрещено редактирование затронутого региона.
## UX-13 Фото, локализация, доступность
Photo mode меняет только presentation lighting/camera; дневной/вечерний профиль сохраняется как настройка представления вне authoritative economy/geometry snapshot. Фото экспортируется через системный механизм по явному действию; отказ разрешения не ломает проект. RU/EN/KK locale keys для ошибок, условий, материалов, единиц и множественных форм; missing key имеет безопасный fallback, пользовательский текст не интерпретируется как markup. Ключевые операции доступны без точного multitouch: zoom, orbit, snap и confirm buttons, numeric length input. Reduced motion выключает необязательные анимации. Размер 48dp проверяется на физическом устройстве с DPI conversion, 150% text scale не скрывает confirm/cancel. Screen reader support остаётся spike, не утверждённой возможностью.
UX-T17 background during commit recovers exact receipt; no duplicate charge.
UX-T18 unknown outcome disables editing until recovery.
UX-T19 order scene label and balance never display personal wallet as order funds.
UX-T20 project creation failure leaves gallery unchanged.
UX-T21 photo export permission denied preserves snapshot.
UX-T22 selection after split resolves committed remap or clears safely.

## UX-14 Asset download controls
Catalog cards show Ready/Download/Downloading/Paused/Failed, dependency download size and progress. Selection requests verified asset before quote confirmation; no charge for download. Settings: Wi-Fi-only auto prefetch, cache usage, clear unused, download project for offline; explicit cellular override. Missing existing visual asset uses placeholder and safe editing policy from ASSET_STREAMING.
