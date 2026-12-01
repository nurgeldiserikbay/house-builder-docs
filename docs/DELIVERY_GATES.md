# Критерии завершения проектирования и передачи в реализацию
## Разделение статусов
MASTER_CHECKLIST оценивает качество документации (0–3 на пакет), IMPLEMENTATION_CHECKLIST — код/прототипы. Балл 3 требует документированной проверки противоречий, конкретных критериев, traceability и списка оставшихся решений с gate. Технические результаты нужны до принятия соответствующего ADR/release, но не подменяются документацией. Если исходная методика требует результат исследования для закрытия конкретного пакета, не повышать его до 3 до evidence или явного согласования разделения владельцем.
## Подтверждённая база
Commit 38aeced928143b16e44ab1d5877b853a75ea3114; workflow run 46353063193 success: 15 schemas, 24 file fixtures, 6 generated save vectors, 8 topology fixture structure checks, 13 structural reference checks, 47 requirement ID links. Ссылка: https://github.com/nurgeldiserikbay/house-builder-docs/actions/runs/46353063193 . Это evidence tooling, не domain/Unity tests.
## Review pass
Для каждого пакета записать reviewed baseline, документы и связанные requirements, проверенные cross-links, найденные и исправленные issues, remaining decisions, критерии приёмки и evidence. Проверить семантику, не только наличие ID. Future requirements должны иметь scope и gate, но не считаться реализованными.
## Design handoff gate
- Scope MVP и порядок R1–R6 согласованы.
- 47 требований имеют проверяемые критерии; пробелы отмечены.
- Схемы и fixtures проходят CI, известные расхождения устранены либо имеют владельца/gate.
- Контракты расширяемости и data-only pack проверены на уровне дизайна.
- ADR и риски содержат способ проверки.
- CLAUDE.md и implementation checklist готовы.
## Implementation readiness gate (отдельно)
S1–S6 реально выполнены; Unity/IL2CPP и устройства проверены; durable storage, topology и extension proof подтверждены; выбранные библиотеки и лицензии утверждены. При провале пересмотреть соответствующий ADR. Не выдавать 100% документации за 100% игры.
## Открытые решения владельца
Min/target devices (Unity 6000.6.8f1, targetSdk 36 выбраны 2026-12-01; minSdk 26 предложен, ADR-18), art direction, возрастная аудитория, коммерческая модель, контентный бюджет. До решения допустимы reversible prototypes, но не публикация.

## Итог прохода I
Последняя проверенная база: 7c6fc498f81176d14863d26751e6374dfc94e9d7, CI run 46360673886 success. Текстовый аудит завершён; критерии дизайна ожидают принятия и технического evidence по MASTER_CHECKLIST. См. [HANDOFF](HANDOFF.md) и [OPEN_DECISIONS](OPEN_DECISIONS.md). Допустим переход к R1 после предоставления implementation repo; R1–R6 не объявлены завершёнными. 
