# Безопасность и приватность — v0.7
## SEC-01 Границы доверия
MVP — локальная одиночная игра без обязательного аккаунта, платежей и онлайн-соревнований. Игрок контролирует устройство и локальные файлы: невозможно гарантировать защиту локальной валюты от владельца устройства. Защищаем целостность обычных операций и сохранений, не заявляем античит серверного уровня. Сетевые функции включаются отдельно после оценки угроз.
## SEC-02 Модель угроз
| Угроза | Контроль | Остаточный риск |
|---|---|---|
| Повреждение сохранения, сбой питания | Атомарный commit, backup, checksum | Потеря обеих копий |
| Некорректный импорт | Ограничения размера, схемы, глубины и ссылок | Неизвестные ошибки парсера |
| Подмена каталога | Подписанный manifest, hashes, pinning | Компрометация доверенного ключа |
| Вредоносные assets | Allowlist типов, build validation, resource quotas | Уязвимость движка |
| Дублирование покупки/награды | Идемпотентность, транзакции, ledger | Намеренная правка локального файла |
| Перегрузка геометрии | Лимиты сложности, времени и размера batch | Неизвестные worst cases |
| Утечка данных | Минимизация, редактирование логов, добровольный экспорт | Данные, которыми игрок сам поделился |
## SEC-03 Недоверенные данные
Импорт проекта, blueprint, manifest, локализация и сохранения валидируются до создания ресурсов или изменения мира. Ограничить размер файла, распакованный размер, глубину, число entities/components, длину строк, координаты, число ссылок и итераций. Проверять checked arithmetic, конечность чисел, допустимые версии, циклы и владение. Не использовать полиморфную десериализацию с произвольными CLR type names, reflection activation из данных, исполняемые скрипты, пользовательские shaders или native plugins. Не принимать пути за пределами sandbox, абсолютные пути, traversal, symlink extraction. Не разрешать сетевые URL из импортированных определений. Ошибка сохраняет исходник и прежнее состояние; вывод диагностик ограничен.
## SEC-04 Контент и цепочка поставки
Базовый контент встроен в подписанное приложение. Curated remote visual assets — MVP по ADR-13; extended packs — R9: доверенный HTTPS endpoint, подпись canonical manifest, hash каждого platform artifact, ограничения размера, version compatibility и атомарная активация. Ключ подписания хранить вне репозитория и приложения; клиент содержит публичный ключ. Ротация через доверенное обновление или подписанную цепочку ключей, явная политика revocation и защита от downgrade до отозванного manifest. Не активировать непроверенный каталог. Отзыв пакета сохраняет данные объектов и использует безопасные placeholders. Не выдавать произвольным пользователям возможность загружать AssetBundles: пользовательские проекты только ограниченный data format. Проверять лицензии, зависимости, provenance и обновления движка; SBOM/lockfiles при сборке. 
## SEC-05 Экономика и команды
Preview и UI не авторитетны. Проверять actor scope, mode, revision, payload version, entity ownership, цену, ограничения, inventory и commandId в commit. Никакой прямой записи баланса из UI/событий. RewardClaim хранится независимо от undo. Для будущих реальных покупок сервер проверяет магазинные receipts, уникальность transaction IDs, refund/revocation и выдаёт entitlements; клиентский баланс не доверенный. Не встраивать сервисные ключи в APK. Будущий сервер не принимает произвольный локальный snapshot как доказательство валюты.
## SEC-06 Приватность
MVP без сбора адреса, контактов, геолокации, микрофона, камеры и идентификаторов рекламы. Фоторежим генерирует изображение виртуального мира, сохраняет/передаёт только по действию игрока. Локальное имя проекта и снимки не отправляются автоматически. Аналитика по умолчанию отключена до выбора политики и согласия где применимо; события ограничены агрегируемыми техническими метриками, без текста игрока, содержимого сохранений, токенов и персональных данных. Crash reports минимизировать и очищать; политика хранения, экспорта и удаления требуется до включения сбора. Не обещать соответствие законам без определения рынков и юридической проверки.
## SEC-07 Будущие аккаунты и онлайн
Серверная авторизация на каждый запрос world/asset/share; проверка ownership и роли, least privilege, rate limits, quotas, audit logs, защищённые токены, TLS, отзыв сессий, удаление аккаунта и данных. Cloud revision CAS сохраняет конфликтующие версии. Публичные шаблоны и посещения домов требуют moderation, report/block, ограничений публикации и возрастной политики; чат не входит в MVP. Мультиплеер — отдельный threat model с server-authoritative commands и защитой от replay. 
## SEC-08 Релиз
Секреты в CI secret store, минимальные права токенов, protected release signing, dependency scanning, запрет debug credentials, review разрешений Android manifest, проверка логов и импортов. Уязвимости severity critical/high блокируют релиз до исправления либо документированного решения владельца риска, без исключения для нарушения целостности и приватности.
## Приёмка
SEC-T01 oversized/deep JSON отклонён без OOM.
SEC-T02 traversal/absolute paths не записывают вне sandbox.
SEC-T03 неизвестный typeId не исполняет код.
SEC-T04 циклические ссылки и переполнение отклонены.
SEC-T05 повреждённый manifest/hash не активируется.
SEC-T06 отозванный пакет не активируется повторно (MVP для curated asset delivery, ADR-13).
SEC-T07 повтор reward/purchase не дублирует валюту.
SEC-T08 creative import не переносит деньги/entitlements.
SEC-T09 лог не содержит содержимое сохранения и секреты.
SEC-T10 офлайн запуск не запрашивает лишних разрешений.
SEC-T11 отказ импорта не меняет исходный мир.
SEC-T12 чужой worldId запрещён сервером (future).
SEC-T13 повтор receipt не выдаёт entitlement дважды (future).
SEC-T14 сканирование release build на секреты и debug flags.
SEC-T15 удаление локального проекта требует подтверждения и очищает его пользовательские данные.
## Открыто
Возрастная аудитория, рынки, privacy policy, алгоритм подписи, хранилище ключей, cloud provider и SDK монетизации. Требования к удалённым пакетам и серверу — проектные, не реализованные.

## SEC-09 Import boundary and provisional quotas
До чтения полного файла проверить ограниченный поток bytes; не доверять content length и extension. Для прототипа S3/S5: envelope 64 MiB, decoded payload 32 MiB, JSON depth 64, string 65536 Unicode code points, token/node budget 2 million. Это защитные ceilings для исследования, не гарантированная вместимость игрового мира; измерить на low device и согласовать с save limits. Проверять лимиты во время streaming parse/decode, до больших allocations; aggregate budgets применяются вместе с per-array schema limits. Запретить duplicate keys, NaN/Infinity, invalid UTF-8, oversized numbers и noncanonical integer strings в известных typed fields. Unknown JSON numeric values сохраняются без precision loss только в пределах bounded codec. Локальные refs разрешаются через allowlist registry, без сетевых запросов и arbitrary CLR types. Никаких ZIP imports в MVP. Logical asset keys — относительные ASCII segments без пустых сегментов, ".", "..", backslash, colon, percent-encoding, query/fragment; не интерпретировать как filesystem paths или URL. Фактический platform resolver проверяет containment и provenance отдельно. Rejected input не изменяет существующие файлы, ledger, catalog и runtime resources.
## SEC-10 Release and privacy boundaries
Default offline-capable build разрешает только опциональную загрузку подписанных ассетов с allowlisted endpoint; analytics/ads/other online SDK требуют отдельного ADR и privacy review; фактические permissions и исходящие соединения проверяются в release APK на устройстве. Локальный export/share только по явному действию через OS picker; не требовать broad storage access. Project deletion удаляет принадлежащие проекту slots/markers/backups/cache thumbnails после подтверждения, не затрагивает экспортированные копии и чужие проекты; не обещать forensic secure erase. Логи ограничены error code, build/version и техническими счётчиками; исключить payload, свободный текст, пути с пользовательскими именами, tokens и keys. Секреты signing и CI не доступны непроверенным PR; production publishing — отдельный approval gate. Docs workflow имеет read-only token, timeout; pin сторонних actions и аудит зависимостей обязательны перед production pipeline. Critical/high defects affecting integrity/privacy/security не допускают waiver; остальные high risks — только documented owner decision согласно release gate.
SEC-T16 duplicate keys, invalid UTF-8 and non-finite tokens rejected.
SEC-T17 logical asset key traversal, URL and encoded separators rejected.
SEC-T18 actual streamed bytes/depth/token limits enforced before allocation.
SEC-T19 offline release APK network and permission inspection.
SEC-T20 rejected import leaves previous snapshot and catalog unchanged.
SEC-T21 project deletion removes owned backups without touching external exports.

SEC-T19: offline mode must make no mandatory network requests; explicit asset downloads contact only trusted delivery endpoint, no project data transmitted.
