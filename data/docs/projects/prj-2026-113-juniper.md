# Project Juniper (PRJ-2026-113)

**Objective:** Migrate VeltrixCore event ingestion from RabbitMQ to Apache Kafka.

| Field | Value |
|---|---|
| Project code | PRJ-2026-113 |
| Status | Planned |
| Product | VeltrixCore |
| Project lead | Anand Saxena |
| Executive sponsor | Kenji Tan (Chief Information Security Officer) |
| Start date | 04 Dec 2026 |
| Target end date | 30 Apr 2027 |
| Approved budget | $730,000 |
| Spent to date | $0 |


## Background
VeltrixCore customers and internal teams identified this work as a priority during FY planning. Shreya Mehta, product owner for VeltrixCore, wrote the original PRD.

## Team
| Name | Role | Department | Office |
|---|---|---|---|
| Anand Saxena | Project Lead | Engineering | Pune |
| Rajesh Thomas | Site Reliability Engineer | Engineering | Bengaluru |
| Aswin Gupta | Support Engineer | Customer Success | Bengaluru |
| Nandini Pillai | QA Engineer | Engineering | Kochi |
| Manish Pillai | Senior Software Engineer | Engineering | Pune |
| Clara Schmidt | Data Engineer | Data Science | Berlin |


## Milestones
| Milestone | Target date | Status |
|---|---|---|
| Discovery and design sign-off | 09 Jan 2027 | Pending |
| MVP / internal alpha | 15 Feb 2027 | Pending |
| Customer beta | 24 Mar 2027 | Pending |
| General availability | 30 Apr 2027 | Pending |


## Success metrics
- p95 latency below 300 ms
- Zero SEV1 incidents caused by the rollout

## Key risks
- GPU capacity constraints in the Mumbai region
- Model accuracy may not reach the 90% target on noisy sensor data
- Data migration could exceed the planned maintenance window
