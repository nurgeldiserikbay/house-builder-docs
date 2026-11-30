# Модули и компоненты — спецификация v0.2
## MOD-01 Границы
Модуль — сборка с собственным доменным состоянием, командами, правилами и тестами. Core предоставляет реестр, транзакции, идентичность и контракты; не знает конкретных модулей. Presentation зависит от публичных контрактов, а не внутренних реализаций. Assembly Definitions и тест графа ссылок запрещают циклы.
## MOD-02 Манифест
moduleId (например game.gardening), version, coreApiRange, requiredModules, optionalModules, componentTypes, commandTypes, eventTypes, migrations, tools, capabilities. Все типы namespaced. Дубликат регистрации, несовместимость версии или цикл обязательных зависимостей отклоняют активацию до изменения мира.
## MOD-03 Жизненный цикл
Discover -> ValidateManifest -> ResolveDependencies -> Register -> FreezeRegistry -> LoadAndMigrate -> Activate -> Run -> Deactivate -> Dispose. Регистрация выполняется до загрузки мира. Ошибка обязательного модуля переводит загрузку в безопасный режим без перезаписи; необязательный модуль может быть отключён. Runtime не загружает удалённый исполняемый код. Новые модули поставляются сборкой приложения.
## MOD-04 Контракты (псевдокод)
```csharp
public interface IGameModule {
    ModuleManifest Manifest { get; }
    void Register(IModuleRegistry registry);
    void Activate(IModuleContext context);
    void Deactivate();
}
public interface ILegacyCommandHandlerSketch<T> {
    ChangeSet Plan(T command, IReadOnlyWorld world);
}
public interface ILegacyWorldRuleSketch {
    RuleResult Validate(IReadOnlyWorld proposed, ChangeSet change);
}
public interface IComponentCodec {
    string TypeId { get; }
    int CurrentVersion { get; }
    ComponentEnvelope Migrate(ComponentEnvelope old);
}
```
Это ранние интерфейсы-кандидаты, не компилируемый API; для команд и правил использовать ICommandPlanner/IProjectRule из CORE_INTERFACES. Не создавать параллельные реализации legacy sketches. Контекст даёт read-only queries, command dispatcher, clock, подписки и журнал; не выдаёт произвольную запись в состояние другого модуля. Межмодульные изменения через единую транзакцию с явным владельцем записи. События после commit; повторная команда из подписчика имеет отдельный ID, причинность и защиту от циклов.
## MOD-05 Компонентная модель
Definition — неизменяемая конфигурация каталога; Instance — состояние конкретного предмета. Envelope: typeId, schemaVersion, payload. Registry описывает schema, dependencies, conflicts, defaultState, codec, validator, optional simulation system. Компоненты не содержат прямых Unity-ссылок. Поведение системы применяется к набору сущностей с нужными компонентами. Не создавать MonoBehaviour на каждый компонент. Уникальность typeId на сущности; множественные порты/слоты — коллекция внутри компонента со стабильными IDs.
## MOD-06 Базовые возможности
Placement (allowed surface tags, snap, rotation, bounds); Collision (shape, layer); Attachment (host and local anchor); Surface (semantic keys, geometry, tags); Material (slots and variants); Interaction (action IDs); Storage (capacity and filters); Lighting (parameters/state); Ownership (owner); Value (definition price reference). Electrical, Water, Growth и прочие регистрируются соответствующими будущими модулями, а не пустыми реализациями в Core.
## MOD-07 Инструменты и действия
ToolDescriptor: toolId, localizationKey, iconRef, category, requiredCapabilities, availability query, command factory. ActionDescriptor: actionId, target capabilities, conditions, costs, duration, cancellation policy, result command. UI строит список из реестра, скрывает недоступные, показывает причину запрета. Условия повторно проверяются при commit. Длительные действия сохраняют state, start/end ticks, reservations и resultApplied; отмена освобождает резервы.
## MOD-08 Совместимость
Неизвестные поля сохраняются при round-trip. Отсутствие обязательной возможности запрещает использование предмета, но не удаляет его. Версии компонентов мигрируются независимо; неизвестная версия новее поддерживаемой открывается read-only. Отключение модуля прекращает его tick и подписки; состояние сохраняется. Обязательные инварианты мира не могут быть отключены feature flag. Пакеты данных проверяются до активации, не исполняют произвольные скрипты.
## MOD-09 Примеры расширения
A: новый диван — definition + mesh + Placement/Collision/Material; ни одного изменения Core.
B: ёлка — Surface с именованными точками, игрушки — Attachment, гирлянда — Lighting; существующие системы.
C: полив — Gardening регистрирует Growth/Waterable и WaterPlant; использует clock, inventory reservations, события. Старые растения без Growth остаются декоративными.
D: электричество — отдельный граф портов, генераторы/потребители; отсутствие модуля оставляет базовый свет в прежнем режиме, активированная механика вводится только явной миграцией/настройкой мира.
E: новая лестница — GeometryProvider + StructureRule + каталог; не отдельная реализация магазина и сохранений.
## MOD-10 Критерии приёмки
MOD-T01 добавление нового контентного предмета без изменений кода; MOD-T02 тестовый модуль полива без изменений Core; MOD-T03 обнаружение циклических зависимостей и дублированных ID; MOD-T04 сохранение неизвестного состояния после отключения модуля; MOD-T05 миграция старой версии компонента; MOD-T06 отмена длительного действия без утечки резервов; MOD-T07 ошибка обработчика без частичного commit; MOD-T08 повторная активация без двойных подписок; MOD-T09 регистрация инструмента в UI; MOD-T10 тест архитектурных зависимостей.
## Ограничения
Не гарантируется возможность добавления любой мыслимой механики без изменения публичного API. Изменения контрактов — через ADR, версии, адаптеры и совместимость. Требуется технический прототип реестра, транзакций и сериализации на целевой Unity/IL2CPP.

## MOD-11 Registry и ownership
Регистрация staged: сначала валидировать весь dependency graph, затем собрать immutable registry; при ошибке не публиковать частичный набор. Необязательная зависимость отсутствует — capability недоступна; если присутствует и используется, её версия совместима, порядок регистрации учитывает фактические зависимости. Цикл активных зависимостей отклоняется. CollectionDescriptor: ownerModuleId, collectionId, codec, validator, reversibility, schemaVersion. Только владелец предоставляет изменения; coordinator проверяет составной ключ и права записи. Межмодульная команда запрашивает planner contribution владельца, не мутирует его коллекцию напрямую. Activation/Deactivate не изменяет durable world вне команды/миграции. Unknown optional payload сохраняется; определить зависимую область или открыть весь проект read-only.
MOD-T11 ошибка регистрации оставляет предыдущий immutable registry без частичных типов.
MOD-T12 попытка записи чужой коллекции без contribution отклоняется.
MOD-T13 присутствующая optional dependency с несовместимой версией или циклом не активируется.
