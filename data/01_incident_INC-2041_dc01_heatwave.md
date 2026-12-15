# Incident Report INC-2041: DC-01 cooling strain during July heat wave

Source type: Incident report
Facility: DC-01 (Phoenix, Arizona). Water-cooled. Hosts AI workloads.
Dates: 2026-07-14 to 2026-07-18
Author: Maya Chen, Facilities Lead, DC-01
Severity: SEV-2 (no outage, training jobs throttled)

## What happened
A five-day heat wave pushed outdoor temperatures in Phoenix to a peak of 47°C on July 16. DC-01 was running cooling Configuration A (supply air 18°C, evaporative cooling towers at full duty). Cooling tower makeup water rose 38% compared with the June daily average. Site water usage effectiveness (WUE) peaked at 2.3 L/kWh on July 16. The July monthly average WUE was 1.90 L/kWh, the worst month of the year.

High-temperature alarms fired on the computer room air handlers serving Row C, where most of cluster PHX-AI-C3 sits (servers phx-ai-301, phx-ai-302, phx-ai-304 and phx-ai-305). Row D (phx-ai-303, phx-ai-306) stayed within limits. To protect hardware, the AI training jobs on phx-ai-301 and phx-ai-302 were throttled for about 30 hours.

## Contributing factors
1. Extreme ambient temperature (above 43°C for five days).
2. Configuration A keeps supply air cold, which forces the evaporative towers to run hard in hot weather.
3. Servers phx-ai-304 and phx-ai-305 were almost idle (batch inference, under 20% utilization) but still drew more than 3 kW each and added heat to Row C.

## Action items
- AI-1: Test an alternative cooling configuration that uses less water. Owner: Maya Chen. Tracked as experiment EXP-017.
- AI-2: Review whether the low-utilization servers phx-ai-304 and phx-ai-305 are still needed. Owner: Raj Patel, Infrastructure Engineer.
- AI-3: Report the water impact to the sustainability team. Owner: Lena Ortiz, Sustainability Manager.
