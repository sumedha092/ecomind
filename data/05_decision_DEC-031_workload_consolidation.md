# Engineering Discussion DEC-031: Consolidate PHX-AI-C3 batch inference

Source type: Engineering chat thread (exported from #infra-dc01)
Date: 2026-10-08
Participants: Raj Patel (Infrastructure), Maya Chen (Facilities, DC-01), Tom Becker (Site Lead, DC-03), Lena Ortiz (Sustainability)

**Raj Patel:** Following up on the Q3 energy report and INC-2041 AI-2. phx-ai-304 and phx-ai-305 averaged 15% utilization in Q3 and burned 14,698 kWh. I want to move their batch inference onto phx-ai-301 and phx-ai-302 and power both down. Roughly 4,900 kWh a month saved.

**Tom Becker:** Careful. We did almost exactly this at DC-03 in 2025 (EXP-009). Electricity dropped 9%, then the packed servers made a hot spot and cooling water went up 12% until we added containment.

**Maya Chen:** Same worry here. 301 and 302 are in Row C. That is the row that alarmed during the July heat wave. Packing more work into Row C is the wrong direction.

**Raj Patel:** Fair. 303 and 306 are in Row D, at 69% to 80% utilization, and have headroom. I can move the batch jobs there instead.

**Lena Ortiz:** From the water side, removing two idle servers from Row C also lowers the load on the Row C air handlers. That should help us stay under 1.4 L/kWh next summer.

**Maya Chen:** Agreed on Row D. On cooling: Configuration B stays the default for now. I will confirm the summer plan once we know how it behaves in real heat.

## Decision
1. Move batch inference from phx-ai-304 and phx-ai-305 to phx-ai-303 and phx-ai-306 (Row D), not to Row C.
2. Power down phx-ai-304 and phx-ai-305 by 2026-11-15. Owner: Raj Patel.
3. Keep cooling Configuration B as default. Summer cooling plan still open. Owner: Maya Chen.
4. Track Row D inlet temperatures for 30 days after the move to catch an EXP-009 style hot spot.
