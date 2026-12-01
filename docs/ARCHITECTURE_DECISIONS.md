# ADR register — v0.9
Статус: предложенные проектные решения, не подтверждённые техническими испытаниями. Accepted-for-design означает согласованность документации, не доказательство реализуемости.
| ADR | Решение | Альтернатива и причина | Проверка / gate |
|---|---|---|---|
| ADR-01 | Чистое C# ядро + Unity adapter, модульный монолит | Unity-only logic затрудняет тестирование; микросервисы избыточны для офлайн | S2, EX-T02, MOD-T10 |
| ADR-02 | Авторитетный граф и параметрическая геометрия | Готовые meshes не обеспечивают свободную перестройку | S1, GEO-T01–15 |
| ADR-03 | Фиксированные мм, точные предикаты, отказ fractional crossing в MVP | Float topology нестабильна; рациональное хранение усложняет формат | S1, GEO-T04; UX spike |
| ADR-04 | Project root как атомарная граница | Два отдельных файла для заказа и кошелька не обеспечивают атомарность | S3, ECO-T15, SAVE-T03/04 |
| ADR-05 | Versioned JSON snapshot, переход на journal при необходимости | Бинарный формат преждевременно усложняет миграции | S3, PERF-T04 |
| ADR-06 | Композиция компонентов и typed registry | Иерархия классов предметов растёт комбинаторно | EX-T01–08 |
| ADR-07 | Immutable versioned catalog + signed data-only packs | Перезапись определения ломает старые дома; удалённый код опасен | S5, CAT-T05/15/17 |
| ADR-08 | Один этаж в UI, многоуровневая модель | Полный многоэтажный редактор увеличивает риск первого релиза | R3, R7 |
| ADR-09 | Creative/Progression отдельные проекты | Общий баланс допускает перенос бесплатных предметов | ECO-T12, SAVE-T15 |
| ADR-10 | Офлайн Android-first, онлайн отдельно | Обязательный backend увеличивает стоимость и риск | E2E-07, R6 |
| ADR-11 | URP, styled 3D, runtime lighting | Статический bake несовместим с постоянной перестройкой | S4/S5, PERF-T15 |
| ADR-12 | Heightfield для поверхности, подземные объёмы отдельным расширением | Voxel terrain слишком дорог для MVP | LAND-T05/06, R7 |
| ADR-13 | Offline bootstrap + progressive signed curated asset delivery in MVP | All assets bundled increases install size; mandatory downloads break offline core | S5, ASSET-T01–12, R6 |
| ADR-14 | Четыре репозитория: docs, game (Unity), admin (web), server; админка — data-only авторинг с публикацией через CI и offline-подпись | Монорепо смешивает Unity/LFS/лицензии и веб-деплой; хранение ключа в админке делает её точкой компрометации каталога | REPO-T01–05, OD-20 |
| ADR-15 | (accepted by owner 2026-12-01, OD-21) RewardClaim является барьером истории: claim очищает undo/redo стеки сцены, где выполнено задание | Возврат при undo после claim даёт награду без затрат; clawback награды требует отрицательных балансов | ECO-T28, ECO-T29 |
| ADR-16 | (accepted by owner 2026-12-01, OD-22) Повторяемый заказ открывает новый оплачиваемый cycleId сразу после submit предыдущего; номер цикла — монотонный счётчик, не время | Время устройства недоверенное (SAVE-02); ротация усложняет и может создать тупик | ECO-T30, ECO-T31 |
| ADR-17 | (accepted by owner 2026-12-01, OD-23) Разблокировки и кошелёк Progression принадлежат проекту; общий профиль игрока — позднее миграцией | Общий профиль требует второго durable root и межфайловой атомарности (ADR-04) | ECO-T32 |
| ADR-18 | (Unity version и targetSdk — решение владельца 2026-12-01; minSdk/ABI/graphics — proposed) Toolchain baseline: Unity 6000.6.8f1, Android targetSdk 36, minSdk 26, ARM64-only IL2CPP, Vulkan с OpenGL ES 3.x fallback; pure C# домен компилируется как .NET Standard 2.1 / C# 9, чтобы один и тот же код собирался Unity и внешним test harness | Более низкий minSdk расширяет охват, но добавляет старые GPU/драйверы и хрупкое хранилище; ARMv7 удваивает IL2CPP сборку при малой доле устройств; новее C# недоступен в Unity без нестандартных настроек | REPO-05, S2 (IL2CPP), S3 (Android storage), S4/S5 (devices) |
Каждое решение при реализации получает owner, дату, исходные результаты, статус proposed/validated/superseded и ссылку на evidence. Изменение ADR обновляет затронутые требования и миграции.
