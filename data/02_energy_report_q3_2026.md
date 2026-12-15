# DataCore Q3 2026 Energy Report

Source type: Energy report
Period: July to September 2026
Author: Raj Patel, Infrastructure Engineer
Data: monitored server sample in server_telemetry_q3_2026.csv (IT energy only)

## Facility summary (monitored servers)
| Facility | Location | July IT energy | Sept IT energy | PUE July | PUE Sept |
|---|---|---|---|---|---|
| DC-01 | Phoenix | 22,035 kWh | 21,194 kWh | 1.38 | 1.35 |
| DC-02 | Oregon | 2,634 kWh | 2,545 kWh | 1.12 | 1.10 |
| DC-03 | Texas | 2,485 kWh | 2,378 kWh | 1.29 | 1.25 |

DC-01's PUE improved in September, but most of that is cooler weather. Facilities estimates that cooling Configuration B (introduced September 1, see EXP-017) uses about 4% more cooling energy than Configuration A at the same outdoor temperature, because it runs fans harder.

## Finding: idle servers in cluster PHX-AI-C3
Servers phx-ai-304 and phx-ai-305 in DC-01, Row C, run batch inference jobs. Their average utilization across Q3 was 15% (phx-ai-304: 17%, phx-ai-305: 12%). Each server still draws 3.2 to 3.5 kW because GPU servers have a high idle floor.

- July: the two servers used 4,970 kWh together, 22.6% of DC-01's monitored IT energy, while doing about 8% of the cluster's work.
- Q3 total: 14,698 kWh for the two servers.

phx-ai-303 and phx-ai-306 (Row D) run inference at 69% to 80% utilization and have headroom for more jobs.

## Other observations
- tx-gen-202 in DC-03 averaged 35% utilization. Worth watching, lower priority because DC-03 power draw per server is much smaller.
- DC-02 storage servers are steady at 40% to 55% and air-cooled. No action.

## Recommendation
Evaluate consolidating the batch inference from phx-ai-304 and phx-ai-305 onto other PHX-AI-C3 servers and powering both down. This links to INC-2041 action item AI-2.
