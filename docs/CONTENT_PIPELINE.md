# Универсальный каталог и контентные пакеты — v0.4
## CAT-01 Цель
Новые предметы, материалы, стили, формы существующих типов и коллекции добавляются данными без изменения Core. Новое поведение требует зарегистрированного компонента/модуля и обновления приложения. Контентные пакеты не являются механизмом загрузки произвольного кода.
## CAT-02 Идентичность и структура
DefinitionRef = namespaced ID + immutable version. ID например game.base.furniture.sofa_01. Не переиспользовать удалённые ID. Категории — расширяемое дерево taxonomy с stable IDs, localization keys и tags; не enum для всего магазина. Definition содержит schemaVersion, kindId, categoryId, tags, styles, assetRefs, localization, components, variants, priceRuleId, unlockRuleId, entitlementRef optional. Instance хранит DefinitionRef и собственное состояние. Переход между несовместимыми версиями только миграцией. Товар может быть скрыт из продажи, но остаётся разрешимым для старых домов.
## CAT-03 Пример определения
```json
{
  "id": "game.base.furniture.table_01",
  "version": 1,
  "schemaVersion": 1,
  "kindId": "game.object",
  "categoryId": "furniture.tables",
  "tags": ["indoor", "modern"],
  "assetRefs": {"model": "base/table_01", "thumbnail": "base/table_01_thumb"},
  "localizationKey": "item.table_01",
  "components": [
    {"typeId": "game.placement", "schemaVersion": 1, "payload": {"allowedTags": ["floor"]}},
    {"typeId": "game.surface", "schemaVersion": 1, "payload": {"keys": ["tabletop"]}},
    {"typeId": "game.material", "schemaVersion": 1, "payload": {"slots": ["wood", "legs"]}}
  ],
  "priceRuleId": "price.table_01"
}
```
Иллюстративная неполная запись: production schema дополнительно требует bounds, collision proxies, transform и данные поверхностей. Валидатор отклоняет неполное определение. Компоненты и схемы принадлежат соответствующим модулям.
## CAT-04 Manifest
PackManifest: packId, version, schemaVersion, appApiRange, requiredModules, requiredPacks (version ranges), definitions, platformArtifacts, locales, licenseManifest, contentHashes, signatureRef. Для каждой платформы отдельные совместимые Addressables bundles и каталог. Manifest и зависимости разрешаются до активации; дубликаты ID+version с разным содержимым, цикл зависимостей и несовместимые API запрещены. Lockfile фиксирует точные версии и хеши для сохранения/релиза. Разрешение версий детерминировано; обновление не меняет lock существующего мира без миграции.
## CAT-05 Производственный pipeline
Import source -> проверка лицензии -> нормализация единиц/pivot/axis -> LOD и collision proxy -> semantic slots/surfaces -> definition editor -> localization -> thumbnail -> schema validation -> dependency validation -> scene smoke tests -> platform build -> hash/sign -> staging -> release. Хранить исходники отдельно от runtime bundles. Автоматический отчёт с ID, severity, field path, remediation. Ошибка блокирует публикацию; warning требует явного принятия. Unity importer/editor tools не попадают в runtime сборку.
## CAT-06 Валидация
Проверять уникальность и стабильность ID, существование assets, tags, taxonomy, price/unlock rules, component versions и зависимости; конечные размеры и bounds; корректность pivot, scale, normals, mesh indices, UV, LOD, collider, surface anchors; отсутствие неизвестных обязательных компонентов; shader allowlist; лимиты mesh/texture/audio/decompressed size; лицензии и атрибуцию; наличие fallback локализации; отсутствие executable scripts и произвольных URL. Remote packages принимаются только от доверенного подписанного источника, с хешами всех артефактов. Подпись не заменяет проверку содержимого.
## CAT-07 Доставка и кэш
Базовый каталог и минимальный набор ассетов встроены для офлайн игры. Постепенная загрузка доверенных дополнительных визуальных ассетов входит в MVP по ASSET_STREAMING; расширенные gameplay packs/UGC — R9+. Встроенные пакеты проверяются до сборки. Дополнительные пакеты — download to staging, проверка подписи/хешей/совместимости, атомарная активация manifest. Сбой или нехватка диска сохраняет прежний каталог. Download resume допустим только при неизменном hash. Кэш использует pin/refcount; нельзя удалять обязательные ресурсы активного мира без предупреждения и fallback. Отсутствующий пакет отображает безопасный placeholder с сохранёнными ID и state; неизвестная collision/structural capability блокирует опасное редактирование. Покупка реальными деньгами и entitlement отдельно от факта скачивания.
## CAT-08 Внутренние редакторы
Item Editor — определение, компоненты, preview модели, surface/collision gizmos.
Material Editor — профили материалов, слоты и варианты.
Building Element Editor — геометрический provider, параметры, соединения, правила.
Blueprint Editor — экспорт подграфа мира, новые ID при импорте, стоимость и проверка всех зависимостей.
Pack Builder — манифест, зависимости, размеры, platform builds.
Catalog Browser — дерево категорий, фильтры, локализация, статус публикации.
Quest/Recipe Editor — только разрешённые типы условий и действий, расширяемые registry.
Validator/Thumbnail Generator — автоматизированные проверки и изображения.
MVP: данные в репозитории, Unity inspectors и CI validator; отдельная административная панель после подтверждения необходимости.
## CAT-09 Эволюция
Christmas pack: ёлка с точками крепления, игрушки Attachment, гирлянды Lighting.
Scandinavian pack: модели, материалы, variants, существующие компоненты.
Garden pack: декоративные растения, Outdoor placement; интерактивный полив только при Gardening.
Smart home pack: зависит от зарегистрированного модуля Automation, отдельное обновление приложения.
Новые категории автоматически доступны через taxonomy; новые инструменты через ToolDescriptor. Контент не создаёт новые правила обхода экономических или структурных инвариантов.
## CAT-10 Релизы
Staging catalog -> проверка golden saves -> smoke tests на платформах -> публикация подписанного manifest -> мониторинг ошибок загрузки -> rollback на совместимый manifest. Не откатывать сохранение на старую схему без проверенной обратной миграции. Revocation опасного пакета переводит затронутые объекты в безопасный режим, не уничтожает сохранения. Пользовательские шаблоны в будущем — отдельный untrusted data format без произвольных bundles; лимиты, модерация и sandbox validation.
## Приёмка
CAT-T01 новый стол добавлен только данными.
CAT-T02 новая категория появляется без изменения кода UI.
CAT-T03 сезонный пакет подключён без нового бинарника.
CAT-T04 новая механика без зарегистрированного модуля отклонена.
CAT-T05 конфликт ID и версии отклонён.
CAT-T06 цикл зависимостей отклонён.
CAT-T07 несовместимый platform bundle не активируется.
CAT-T08 повреждённый hash/подпись отклонены.
CAT-T09 прерванная загрузка сохраняет активный каталог.
CAT-T10 скрытый из магазина предмет загружается в старом доме.
CAT-T11 неизвестный компонент сохраняется без опасного редактирования.
CAT-T12 импорт шаблона создаёт новые ID и корректную цену.
CAT-T13 oversized asset блокирует публикацию.
CAT-T14 недостающий перевод использует fallback.
CAT-T15 старое сохранение проходит golden compatibility test.
CAT-T16 отсутствующая лицензия блокирует публикацию.
CAT-T17 попытка внедрить исполняемый код отклонена.
## Открыто
Конкретные JSON Schema, выбор формата подписи и управления ключами, CDN, Addressables update workflow, бюджеты ассетов, лицензирование, CI pipeline. Предлагаемые контракты ещё не проверены в Unity.

## CAT-11 Taxonomy and version resolution
Taxonomy schema хранит stable categoryId, optional parentId, localizationKey, sortOrder, tags. Уникальность ID, существование родителей и отсутствие циклов проверяет resolver. Сортировка sortOrder, затем ID ordinal; перевод не меняет ID. Definition styles/variants/unlockRuleId/entitlementRef формализованы как optional draft fields; variantId уникален внутри definition; overrides только зарегистрированных компонентов, не обходят collision/geometry validation. EntitlementRef не активирует IAP в MVP. PackManifest schema фиксирует artifact hashes в platformArtifacts и manifest hash в catalogLock; отдельное contentHashes поле пока не входит в транспортный профиль. Remote signing для curated asset delivery обязателен до R6; расширенная публикация R9. Скрытый товар остаётся разрешимым по pinned ref; разные версии не заменяют друг друга молча. 
CAT-T18 taxonomy missing parent, duplicate ID and cycle rejected.
CAT-T19 duplicate variant IDs or unregistered component override rejected.
CAT-T20 old pinned definition resolves after newer version installed.

## CAT-12 Progressive asset delivery
Нормативные требования: [ASSET_STREAMING](ASSET_STREAMING.md). Offline bootstrap, metadata-first catalog, lazy model download, verified cache, signed publication, no charge before Ready. Asset delivery is separate from new code modules.
