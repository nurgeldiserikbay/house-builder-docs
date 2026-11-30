# Стратегия тестирования — v0.7
## TEST-01 Цели и доказательства
Тесты привязаны к FR/NFR и идентификаторам WM/MOD/GEO/STR/PL/MAT/LAND/CAT/GDD/ECO/SAVE/UX/PERF/SEC/TX. Acceptance IDs в документах — требования к будущим тестам, не прошедшие тесты. Для каждого: test ID, requirement IDs, fixture version, expected result, implementation path, build SHA, environment, result, evidence artifact. Статусы planned/implemented/passed/failed/blocked/not applicable; future scope не считать пройденным.
## TEST-02 Слои
Domain unit tests (чистый C#): координаты, топология, правила, расчёт цены, команды, ledger, компоненты, миграции. Integration: registry+world+transactions+inventory+catalog+persistence. Unity EditMode: importers, mesh/collider generation, asset validation. PlayMode: input, tools, projection, camera, preview, save state, loading. Device tests: Android release/IL2CPP, touch, pause/resume, crash injection, thermal/memory. E2E: от пустой земли до меблированного дома и повторной загрузки. Не подменять интеграцию mock-тестом там, где проверяется реальная файловая система или Unity rendering.
## TEST-03 Golden fixtures
Версионированные исходные данные с каноническим ожидаемым результатом: прямоугольник, L-контур, T/X, вложенные контуры, проём, перекрытие с отверстием, перестройка с декором, дом с несколькими уровнями, missing pack, старые сохранения, ошибочные импорты. Отдельно topology, semantic surfaces, canonical snapshot, mesh invariants и визуальные эталоны. Случайные ID нормализуются только там, где тест сравнивает геометрию, не идентичность. Обновление golden результата требует review причины и diff; нельзя автоматически перезаписывать после падения.
## TEST-04 Property-based и fuzz
Генерировать валидные/невалидные графы, последовательности команд и payloads с фиксированным seed и reproducible shrink. Проверять инварианты: после отказа snapshot и баланс неизменны; commit revision увеличивается один раз; ссылки валидны; undo/redo эквивалентен контракту; площади неотрицательны; full/incremental rebuild эквивалентны; повтор команды не дублирует покупку. Ограничить runtime и память; сохранять failing seeds. Fuzz недоверенных импортов и геометрии отдельно от реальных пользовательских файлов.
## TEST-05 Fault injection
Вставлять отказ до записи temp, во время write, flush, marker/rename, после commit до публикации, при восстановлении, миграции, disk full, cancellation и при ошибке подписчика. После повторного запуска должен быть только старый либо новый полностью committed snapshot; деньги, предметы и reward IDs согласованы. Проверять реальные platform semantics на устройстве. Сбой mesh job не меняет domain snapshot; stale revision не публикуется.
## TEST-06 Расширяемость как release gate
EX-T01 новый стол добавляется только definition/assets/locales.
EX-T02 отдельный тестовый Gardening module регистрирует Growth/WaterPlant без изменений Core.
EX-T03 новая GeometryProvider для лестницы использует общие каталог, команды, сохранения.
EX-T04 новый ToolDescriptor отображается без изменения навигационного кода.
EX-T05 старый мир загружается без optional module, payload сохраняется.
EX-T06 повторное включение модуля восстанавливает состояние без двойных подписок.
EX-T07 зависимости цикличны/несовместимы — activation отклонена.
EX-T08 обновление content version не подменяет collision/geometry старого мира.
Доказательство EX-T01/02/03 включает diff по файлам: Core не изменён, кроме осознанного изменения публичного контракта через ADR (такой случай не считается успешным прохождением исходного теста).
## TEST-07 E2E
E2E-01 Create Progression -> plot -> foundation -> walls -> door/window -> floor/roof -> finish -> buy/place sofa -> save -> restart -> compare snapshot.
E2E-02 Creative -> irregular room -> split -> attach objects -> move parent -> undo/redo -> reload.
E2E-03 invalid wall/opening, collision, insufficient funds, stale quote -> unchanged state.
E2E-04 order separate world -> submit -> claim once -> personal wallet updated -> retry no duplicate.
E2E-05 corrupt save -> recovery -> backup -> preserve originals.
E2E-06 old catalog + unknown component -> read-only affected objects -> preserve state.
E2E-07 airplane mode -> start/build/shop base content/save/reopen.
E2E-08 new module and pack -> existing house remains valid.
E2E-09 device background/resume during preview and committed save.
E2E-10 ru/en/kk editor, large font, camera gestures, accessible confirmations.
## TEST-08 CI/CD
PR: markdown/schema checks, compile, domain tests, architecture dependency checks, catalog validation, EditMode where runner available. Main: integration, PlayMode, golden compatibility, Android build, artifact manifest. Release candidate: device matrix, security/privacy review, E2E, performance baseline, crash/upgrade tests, signing review. Unity editor version and packages pinned; runners and licenses configured securely. CI must fail on test runner failure, zero discovered required tests, missing results or timeout. Store logs, XML results, build hash, profiler traces and package manifest; no secrets in artifacts. Flaky tests tracked with owner and expiry; critical failures cannot be ignored by rerunning until green.
## Scope проверок
Каждый тест имеет scope MVP, research или future. EX-T03 использует тестовый провайдер лестницы без выпуска многоэтажного UI. EX-T06 проверяется перезагрузкой с иным составом модулей. SEC-T12/13, SAVE-T16 — future online; SEC-T06 и CAT-T03/07/08/09 обязательны для curated remote asset delivery MVP вместе с ASSET-T01–12. Stress и многоэтажные fixtures — исследования до утверждения лимитов. Future tests не блокируют MVP, но обязательны перед выпуском соответствующей механики.
## TEST-09 Quality gates
All mandatory requirements trace to tests; no unresolved critical/high defects affecting saves, economy, construction validity or security; all mandatory E2E pass on approved device matrix; extension gates pass; performance thresholds approved and measured; rollback/upgrade rehearsal completed. Coverage is diagnostic, not proof of correctness; provisional target domain line coverage 80% with stronger branch/invariant tests for transactions and geometry. Actual threshold ratified after baseline.
## TEST-10 План и открытые решения
Выбрать Unity Test Framework/NUnit-compatible tooling и property-based library после IL2CPP/license spike; определить device matrix, runner budget, evidence retention, screenshot tolerance. До реализации тесты остаются planned. Документ не заявляет прохождение production Unity CI; отдельный docs CI проверяет schemas и reference fixtures.

## TEST-11 Evidence ownership
Каждый FR/NFR получает accountable implementation workstream и IMP-ID; конкретный человек назначается до начала задачи. Владелец не может принять собственное изменение без review по критическим invariants (при solo development — отдельный review pass с воспроизводимыми evidence). Запись теста содержит testId, requirement IDs, scope, build SHA, docs SHA, environment, command, expected/actual, status, evidence location, reviewer. skipped/blocked/not run не считаются passed. not applicable допустим только для явно future scope или утверждённой альтернативы с ADR; mandatory requirement нельзя закрыть таким статусом. CI reference Python не является доказательством прохождения C#/Unity теста. Regression suite связывает каждый исправленный defect с failing-before/passing-after test там, где воспроизводимо.
## TEST-12 Security and fault gates
PR checks: schema/ref lint, parser vectors, deterministic tests. Runtime: actual streaming quotas, hostile input fuzz, asset provenance/containment, release permissions/network, log redaction, signed build, Android crash recovery. Независимая проверка негативного сценария требует доказать неизменность snapshot/ledger/catalog, не только наличие exception. Fault injection matrix covers write/flush/marker/readback/unknown outcome/migration. Release evidence отсутствует => gate blocked. Test environment secrets не сохраняются в logs/artifacts; публичные fixtures synthetic only.
