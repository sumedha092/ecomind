# DataCore Q3 2026 Water Report

Source type: Water and sustainability report
Period: July to September 2026
Author: Lena Ortiz, Sustainability Manager
Note: per-server water figures are illustrative allocations (IT energy x site WUE), not metered per-server water.

## Targets
- DC-01 WUE at or below 1.4 L/kWh by December 2027.
- 15% reduction in DataCore's total water consumption by December 2027, against 2025.

## Why DC-01 matters most
DC-01 is in Phoenix (Maricopa County), an area of high baseline water stress, and it is our only fully water-cooled site. It accounts for more than 90% of DataCore's monitored water allocation. DC-02 in Oregon is air-cooled and in a low water stress area. DC-03 in Texas uses hybrid cooling and is in a medium water stress area.

## Q3 results (monitored servers)
| Facility | July WUE | Aug WUE | Sept WUE | July water | Sept water |
|---|---|---|---|---|---|
| DC-01 Phoenix | 1.90 | 1.72 | 1.28 | 41,868 L | 27,128 L |
| DC-02 Oregon | 0.15 | 0.14 | 0.10 | 395 L | 255 L |
| DC-03 Texas | 0.85 | 0.80 | 0.62 | 2,113 L | 1,474 L |

July was the worst month, driven by the heat wave in incident INC-2041. September met the 1.4 target after cooling Configuration B went live on September 1.

## Caution
Do not treat September as proof that the target is solved. September was 5.7°C cooler on average than July, so part of the drop is weather. See EXP-017 for the weather-adjusted estimate. The real test is next summer.

## Idle servers and water
The low-utilization servers phx-ai-304 and phx-ai-305 were allocated about 24,000 L of water in Q3. Removing their heat load would also reduce load on the Row C air handlers that alarmed in July.
