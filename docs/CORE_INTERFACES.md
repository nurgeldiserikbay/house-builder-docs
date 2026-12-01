# Контракты строительного ядра — проект v1.1
## API boundary
Ниже сигнатуры проектного C# API, не готовая библиотека. DTO types определяются по schemas/ и доменным правилам. Core не ссылается на UnityEngine; все команды и правила работают с immutable snapshots.
```csharp
public interface ICommandPlanner<TCommand> {
    PlanResult Plan(TCommand command, IReadOnlyProject snapshot, PlanningContext context);
}
public interface IProjectRule {
    RuleResult Validate(IReadOnlyProject proposed, ChangeSet changes);
}
public interface IProjectStore {
    ValueTask<StoreResult> CommitAsync(ProjectSnapshot proposed, ulong expectedRevision,
        CancellationToken cancellationToken);
}
public interface ICommandCoordinator {
    PreviewResult Preview(CommandEnvelope command);
    ValueTask<CommitResult> CommitAsync(CommandEnvelope command, PreviewToken token,
        CancellationToken cancellationToken);
}
public interface ITopologyProvider {
    TopologyResult NormalizeAndExtractFaces(LevelGeometry geometry);
}
public interface IGeometryProvider {
    GeometryResult Build(GeometryRequest request);
}
public interface ISurfaceProvider {
    SurfaceResult GetSurfaces(EntitySnapshot entity, GeometryContext context);
}
public interface IAttachmentRemapper {
    RemapResult PlanRemap(ChangeSet structuralChange, IReadOnlyProject snapshot);
}
public interface IStructureRule : IProjectRule {}
```
## Детерминированность
PlanResult содержит proposed change set, affected IDs, errors/warnings, quote, expectedRevision и digest. Planner не пишет в мир и не обращается к UI/сети. PreviewToken связывает command hash, revision, quote и подтверждённые warnings; это локальный consistency token, не секрет. Commit повторно планирует, проверяет token, правила и revision, затем единственным writer сохраняет snapshot. Отмена допустима до durable commit; после точки commit возвращается подтверждённая ревизия, даже при cancellation. Неизвестный outcome требует чтения commit marker/dedup, а не слепого retry.
## Геометрия
TopologyResult: normalized graph, bounded faces with holes, remap, diagnostics. GeometryResult: revision, immutable vertices/indices, collision proxies, semantic surfaces, diagnostics. Domain topology и support проверяются до commit; Unity mesh адаптация после. Provider не меняет мировой state. Системы координат и winding согласуются с WORLD_MODEL.
## Команды
Схема construction-command.v1 охватывает build_wall, move_wall_node, split_wall, add_opening, move_opening, add_foundation, add_slab, add_roof, remove_element. Все payloads версии 1; параметры roof требуют schema соответствующего provider. MoveWall в обзорных документах реализуется через batch перемещения узлов; MoveOpening здесь меняет offset, перенос на другую стену отдельный future command. RemoveElement с return_objects_to_inventory не удаляет несущие зависимые элементы автоматически; неразрешённые structural dependencies блокируют операцию. Отделка, placement, economy и undo/redo формализованы в GAMEPLAY_CONTRACTS; batch — в TRANSACTION_MODEL и batch-command schema.
## Ошибки
VALIDATION_FAILED, REVISION_CONFLICT, COMMAND_EXPIRED, COMMAND_ID_CONFLICT, QUOTE_CHANGED, FRACTIONAL_INTERSECTION, COLLINEAR_OVERLAP, MISSING_SUPPORT, DEPENDENCY_UNRESOLVED, STORAGE_FAILED, COMMIT_OUTCOME_UNKNOWN. RuleResult: code, severity, entityIds, localizationKey, details; UI не анализирует свободный текст. Unknown outcome переводит проект в recovery до определения committed revision.
## Fixtures
fixtures/geometry/topology.v1.json содержит 8 конкретных входов и ожидаемых результатов. Это тестовые данные для будущего C# алгоритма, не доказательство прохождения геометрии. Координаты fixtures — малые целые числа мм; runtime DTO использует десятичные строки. Golden results должны проверяться точными предикатами, а не рендером. Следующие fixtures: проёмы, polygon holes triangulation, surface remap, крыши, опоры.

## Commit outcomes
CommitResult: Committed(receipt), AlreadyCommitted(receipt), NoChanges, Rejected(diagnostics), Conflict(diagnostics), OutcomeUnknown(recoveryKey). Receipt содержит projectId, commandId, actorId, commandDigest, committedRevision и result payload. StoreResult различает durable success, definite failure, unknown outcome. UI не повторяет покупку с новым ID при OutcomeUnknown. Preview digest включает normalized proposed changes, quote и warnings. Canonical JSON/profile and cross-language digest vectors остаются S2 deliverable; не использовать default ToString/GetHashCode.

## Команды редактирования параметров (v1 дополнение)
construction-command дополнен: `set_wall_properties` (толщина/высота/definition, хотя бы одно поле), `update_opening` (ширина/высота/подоконник/вариант без переноса на другую стену), `update_foundation` (новый контур, толщина, отметка; основной путь пристройки — расширение контура фундамента), `update_slab`, `update_roof`. Все проходят полный replan: topology, опоры STR-07/08, remap отделки и креплений, quote разницы стоимости. Уменьшение стоимости не создаёт автоматического возврата, кроме undo (ECO-06).

