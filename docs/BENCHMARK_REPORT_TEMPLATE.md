# Шаблон отчёта измерений — заполняется при R1/R5/R6
Status: NOT RUN. Не подставлять придуманные значения.
- Build SHA / docs SHA / Unity version / package lock / fixture version:
- Device model / Android version / RAM / GPU / graphics API / quality / resolution:
- Power / ambient temperature / thermal status / free disk:
- Run IDs and profiler/raw trace links (minimum 3):
- Warmup 2 min; editing 10 min; thermal soak 30 min:
| Metric | Run 1 | Run 2 | Run 3 | Candidate gate |
|---|---|---|---|---|
| Frame p95 ms (low baseline) | N/A | N/A | N/A | <=33.3 each |
| Preview p95 ms | N/A | N/A | N/A | <=100 each |
| Simple durable commit p95 ms | N/A | N/A | N/A | <=300 each |
| Frame p50/p99 ms | N/A | N/A | N/A | record |
| Projection latency ms | N/A | N/A | N/A | record |
| Peak PSS/managed/native/GPU | N/A | N/A | N/A | ratify after baseline |
| Crash/OOM/ANR | N/A | N/A | N/A | zero |
| Thermal soak | N/A | N/A | N/A | measured and reviewed |
| Retained memory after repeated UI/project cycles | N/A | N/A | N/A | threshold TBD |
Decision: PASS/FAIL/BLOCKED only after actual measurements. Attach deviations, failing runs, owner, remediation, retest. Synthetic metrics fixtures only test aggregation logic.
