# Чеклист программной реализации
Статус на 2026-12-08: реализация идёт в `house-builder-game`. IMP-01–04, 06–12 в работе: код и тесты есть, для R1 есть и замеры на устройстве (`Docs/Decisions/` в game-репозитории, сводка в [docs/OVERVIEW.md](docs/OVERVIEW.md#9-статус-и-что-дальше)). R2 (IMP-08…12) — pure C#, проверен только в облачном CI; Unity и устройство его не запускали. Ни один пункт не закрыт, пока не выполнены все его критерии. IMP-05 не начат. Следующий этап — R3 (IMP-13…19). Не смешивать с MASTER_CHECKLIST документации.
## R1 — spikes
- [ ] IMP-01 Exact topology and polygon fixture prototype.
- [ ] IMP-02 Module registry/codec + extension proof under IL2CPP.
- [ ] IMP-03 Durable storage crash/recovery prototype on Android.
- [ ] IMP-04 Procedural mesh/collider/cutaway/touch prototype.
- [ ] IMP-05 Asset import, license, sample catalog, progressive delivery/cache prototype and device baseline.
- [ ] IMP-06 Gameplay and economy simulation.
## R2 — core
- [ ] IMP-07 Unity project, pinned dependencies, asmdefs, CI.
- [ ] IMP-08 World model and stable IDs.
- [ ] IMP-09 Commands, atomic changesets, revision, undo.
- [ ] IMP-10 Registry, components, rules, migrations.
- [ ] IMP-11 Catalog schemas and validator.
- [ ] IMP-12 Local save, recovery, import/export.
## R3 — construction
- [ ] IMP-13 Land and coordinates.
- [ ] IMP-14 Foundation and walls.
- [ ] IMP-15 T/X intersections and rooms.
- [ ] IMP-16 Openings, slabs, ceilings.
- [ ] IMP-17 Roof and support validation.
- [ ] IMP-18 Mesh/collider/surface projection.
- [ ] IMP-19 Plan/orbit camera and construction editor.
- [ ] IMP-20 Remodel, dependency handling, save/reload.
## R4 — design and gameplay
- [ ] IMP-21 Materials and finish remap.
- [ ] IMP-22 Placement and nested attachments.
- [ ] IMP-23 Economy, inventory, quotes, shop.
- [ ] IMP-24 Creative/Progression isolation.
- [ ] IMP-25 Quest, orders, claim dedup.
- [ ] IMP-26 Tutorial and complete vertical slice.
## R5–R6 — release
- [ ] IMP-27 Outdoor decor, offline base catalog and production progressive asset delivery/cache (ASSET-T01–12).
- [ ] IMP-28 Lighting, photo and visual polish.
- [ ] IMP-29 Localization and accessible controls.
- [ ] IMP-30 Device profiling and thermal/soak tests.
- [ ] IMP-31 Security, privacy, hostile inputs, signed curated asset delivery and revocation.
- [ ] IMP-32 Migration, crash and compatibility tests.
- [ ] IMP-33 Extensibility proof EX-T01–08.
- [ ] IMP-34 Mandatory FR/NFR traceability and E2E.
- [ ] IMP-35 Signed Android release candidate and owner approval.
## Admin/server (scope по OD-20, ADR-14)
- [ ] IMP-36 Admin/server skeleton: auth, roles, audit log, staging/production, schema-generated types from pinned docs SHA (REPO-T01, REPO-T04).
- [ ] IMP-37 Content authoring and publish pipeline: draft -> game CI validation -> approval -> offline signing -> CDN, rollback/revocation (REPO-T02, REPO-T03, REPO-T05).
Каждый пункт закрывается ссылкой на код, тесты, build SHA и evidence; невозможность теста отмечается blocked, не done. Future modules ведутся отдельными чеклистами после утверждения scope.
