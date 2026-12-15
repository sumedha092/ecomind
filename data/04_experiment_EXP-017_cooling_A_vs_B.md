# Experiment EXP-017: Cooling Configuration A vs Configuration B at DC-01

Source type: Historical experiment
Facility: DC-01 (Phoenix)
Owner: Maya Chen, Facilities Lead
Origin: INC-2041 action item AI-1

## Configurations
- Configuration A (baseline, July 1 to 31, 2026): supply air 18°C, evaporative cooling towers at full duty, tower cycles of concentration 3.
- Configuration B (test, September 1 to 30, 2026): supply air raised to 24°C, staged air economizer before evaporative cooling, tower cycles of concentration raised to 5 so less water is blown down.

## Results
| Metric | Config A (July) | Config B (Sept) |
|---|---|---|
| Average daily max outdoor temp | 43.5°C | 37.8°C |
| Highest outdoor temp during test | 47°C | 41°C |
| Site WUE | 1.90 L/kWh | 1.28 L/kWh |
| Cooling energy, same-temperature estimate | baseline | about +4% |
| Thermal alarms | Row C alarms (INC-2041) | none |

Raw WUE fell 33%. After adjusting for the cooler weather, facilities estimates the real water saving from Configuration B is about 20%.

## Trade-off
Configuration B saves water but uses slightly more electricity for fans. It was never tested above 41°C. Behaviour in a 45°C+ heat wave is unknown.

## Related history
EXP-009 (DC-03 Texas, 2025): consolidating general compute onto fewer servers in Row 2 cut electricity by 9%, but it created a hot spot that raised cooling water use by 12% until hot-aisle containment was added. Lesson: saving electricity and saving water can work against each other.

## Recommendation
Keep Configuration B as the DC-01 default. Run a heat test before summer 2027.
