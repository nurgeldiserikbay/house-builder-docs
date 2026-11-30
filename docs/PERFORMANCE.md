# Графика и производительность — v0.6
## PERF-01 Цель
Стилизованный 3D, приближённый к реалистичным материалам: согласованный масштаб, мягкие тени, читаемые поверхности, уютное освещение. Unity URP — предварительное решение; подтвердить на устройстве. Рендер является проекцией WorldState, не источником геометрии/экономики. Графическое качество не должно менять строительные правила.
## PERF-02 Профили и бюджеты
Предварительные цели, а не измеренные результаты. Low: 30 FPS (33.3 ms frame), средний профиль 60 FPS (16.7 ms) при наличии ресурсов, адаптивное снижение качества. Базовая сцена: участок 32×32 м, 100 стеновых сегментов, 300 предметов, 1 уровень. Stress fixture (исследовательский, не обязательный объём MVP): участок 128×128 м, до 2000 сегментов на уровень, до 3000 размещённых экземпляров, несколько уровней до лимита прототипа 8; это инженерная нагрузка, не обещание MVP поддержки. Измерять p50/p95/p99 frame time, peak managed/native/GPU memory где доступно, время загрузки, GC, thermal throttling. Предварительная цель low: p95 <= 33.3ms в базовой сцене после прогрева, отсутствие OOM и критических зависаний; конкретный RAM budget после выбора min device. Preview простого перемещения p95 <= 100 ms; durable commit простой команды p95 <= 300 ms, тяжёлые перестройки имеют progress/cancel до commit. Указанные бюджеты подлежат измерению и пересмотру через ADR.
## PERF-03 Геометрия и задачи
Immutable snapshot + revision для mesh jobs. Dirty-region rebuild стен, проёмов, покрытий, terrain chunks. Отменять/отбрасывать устаревшие задачи, ограничивать очередь, объединять повторные preview updates. Unity API и загрузка ресурсов только в допустимом потоке; domain calculations могут исполняться worker/jobs после профилирования. Mesh/collider/surface publish согласованно. Повторный полный rebuild используется как контроль эквивалентности. Не перегенерировать весь дом при смене цвета мебели.
## PERF-04 Рендер
Профили URP quality: render scale, shadow distance/resolution/cascades, MSAA, post effects, light limits, LOD distances. Использовать shared materials, instancing там, где совместимо, SRP Batcher после измерений; не обещать одновременную выгоду без профилирования. LOD для повторяемых предметов, static batching только для неизменяемых групп, occlusion/culling и пространственные индексы. Скрывать верхние этажи и дальние зоны визуально, но не удалять их из доменной модели. Не создавать уникальный материал на каждый предмет без необходимости.
## PERF-05 Освещение
День/вечер: directional light, ambient/reflections и контролируемые локальные lights. Для редактируемых домов нельзя полагаться на заранее запечённое освещение неизменной геометрии. MVP realtime/пробные гибридные техники, ограничение shadow-casting lights и emissive decorations; визуальный профиль определяет количество дорогих источников. При будущем Electricity модуле источник света читает состояние Lighting/Electrical, не меняет физику от quality setting. Photo mode может повысить качество отдельно, с предупреждением о нагрузке.
## PERF-06 Ассеты
Импорт в метрическом масштабе, согласованный pivot, нормали, UV и texel density; collision proxy отделён от render mesh. Предварительные ориентиры: мебель обычного размера LOD0 2–10k triangles, мелкий декор 0.2–2k, текстуры обычно 512–1024, hero assets до 2048 после проверки. Это не универсальные лимиты: CAT validator использует profile-specific budgets и исключения с отчётом. ASTC/ETC2 варианты по поддержке устройств, mipmaps и texture streaming при совместимости. Не загружать все товары магазина как 3D модели; thumbnails first, lazy loading, bounded cache.
## PERF-07 Память и lifecycle
Addressables handles имеют явного владельца и refcount; release при закрытии preview/проекта, повторное открытие без утечек. Ограниченный object pool для ghost, gizmos, временных meshes; очищать подписки при смене проекта. Контролировать unmanaged meshes/textures/colliders отдельно от GC. Background/resume: завершить или отменить неподтверждённые задачи, сохранить committed состояние, восстанавливать ресурсы после context loss по платформенным требованиям. При low memory освобождать только derived/cache, не пользовательские сохранения.
## PERF-08 Симуляция
Централизованные ticks по системам и активным зонам, отсутствие обязательного Update на каждом предмете. Длительные действия используют сохранённое игровое время и ограниченную catch-up policy; визуальный FPS не влияет на награды. Новые модули объявляют CPU/memory budget и измеряются отдельно. Не выполнять дорогостоящий pathfinding/room detection каждый frame.
## PERF-09 Benchmark protocol
Фиксированные версии приложения, ассетов и сцены; записать модель устройства, OS, graphics API, quality profile, температуру/состояние питания. Android release/IL2CPP build, минимум 3 прогона, прогрев 2 минуты, 10 минут типового редактирования и 30 минут thermal soak. Сценарии: открыть проект, orbit/pinch, строить стену, добавить проём, переместить группу, покрасить комнату, открыть магазин, сохранить, сменить проект. Сохранять raw profiler traces и summary. Editor FPS не заменяет device benchmark. Сравнивать с зафиксированным baseline; регрессии блокируют релиз по утверждённым порогам.
## Приёмка
PERF-T01 baseline frame time на low device.
PERF-T02 stress scene без OOM.
PERF-T03 перемещение ghost в пределах latency budget.
PERF-T04 измерение durable commit.
PERF-T05 incremental rebuild эквивалентен full.
PERF-T06 устаревший mesh job не публикуется.
PERF-T07 смена отделки не перестраивает весь дом.
PERF-T08 открытие/закрытие магазина 50 раз без устойчивого роста памяти.
PERF-T09 смена проектов 20 раз без утечек.
PERF-T10 отсутствующий пакет не вызывает crash.
PERF-T11 30-минутный thermal soak.
PERF-T12 quality switching не меняет WorldState.
PERF-T13 новый модуль укладывается в установленный budget.
PERF-T14 pause/resume во время редактирования.
PERF-T15 проверка UV, теней, LOD transitions и качества визуала на golden scenes.
## Открыто
Список min/target устройств, фактический RAM budget, графические API, точные shader/light profiles, UI stack, производительность geometry и persistence. Не заявлять достигнутые показатели до измерений.

## PERF-10 Measurement contract
Для каждого устройства и quality profile — отдельная серия; три independent runs, не усреднять слабое устройство с сильным. Frame time — elapsed rendered frame interval в ms, включая stalls; исключить только явно размеченный warmup, загрузку измерять отдельно. Nearest-rank percentile: sorted values[ceil(p*n)-1], p in (0,1]. Preview latency от принятого input до отображения соответствующего valid/invalid candidate; coalesced superseded events считаются отдельно, не удалять медленные completed samples. Commit latency от confirm до подтверждённого durable receipt; rendering completion измеряется отдельно. Для low baseline предложены p95 frame <=33.3ms, preview <=100ms, simple commit <=300ms в каждом прогоне. Thermal soak 30 min после warmup; fixed quality profile и adaptive profile тестировать отдельно. Не исключать GC/thermal stalls, фиксировать crash/OOM/ANR и dropped work. Не трактовать 30 FPS cap как гарантию p95. Heavy batch не относится к simple commit; публиковать отдельно с progress/cancellation.
## PERF-11 Resource budgets and degradation
До R1 определить low/target device candidates, RAM/OS/GPU, supported graphics APIs; точный список утверждает владелец. Peak memory: managed, native, GPU where available, OS process PSS, cache resident counts; недоступные показатели явно N/A. Leak scenario: 50 shop open/close, 20 project switch; сравнивать post-cleanup retained memory после одинакового стабилизационного интервала, порог утверждается после baseline. Quality adaptation: уменьшить shadow distance/resolution, render scale, effects, LOD; hysteresis/cooldown, не менять domain colliders, placement rules, world revision или стоимость. При low memory выгружать только unpinned derived assets; отменить preview и предложить recover/reload, не удалять saves. Async mesh jobs bounded per project/revision; discard stale results before allocating/publishing Unity resources; release cancelled allocations.
PERF-T16 nearest-rank frame/preview/commit metric computation verified against golden samples.
PERF-T17 each run independently evaluated; one failing run cannot be hidden by average.
PERF-T18 quality degradation and low-memory handling preserve domain snapshot.
PERF-T19 cancelled/stale projection jobs release handles and never publish old colliders.

## PERF-12 Install size and streaming
Separate compressed store download, installed footprint, verified disk cache, peak temporary download space, resident RAM/GPU and network bytes. S5 validates ASSET_STREAMING; never count disk cache as loaded RAM. Baseline offline core must remain playable. Benchmark cold vs warm catalog/scene, interruption and memory release.
