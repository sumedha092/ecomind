# EcoMind ontology (summary)

File: `datacore_ecomind.owl` (OWL, RDF/XML). Pass it to Cognee's ontology resolver when you build the graph.

## Entity types

- **Organization**
- **Facility**
- **Location**
- **CoolingSystem**
- **CoolingConfiguration**
- **Server**
- **Cluster**
- **Row**
- **Workload**
- **Person**
- **Role**
- **Incident** (a kind of Document)
- **EnergyReport** (a kind of Document)
- **WaterReport** (a kind of Document)
- **Experiment** (a kind of Document)
- **Decision** (a kind of Document)
- **Document**
- **Metric**
- **SustainabilityTarget**
- **WaterStressLevel**
- **WeatherEvent**
- **ActionItem**
- **Recommendation**

## Relations

| Relation | From | To |
|---|---|---|
| operates | Organization | Facility |
| locatedIn | Facility | Location |
| hasWaterStress | Location | WaterStressLevel |
| usesCoolingSystem | Facility | CoolingSystem |
| runsConfiguration | Facility | CoolingConfiguration |
| hasRow | Facility | Row |
| hostsCluster | Facility | Cluster |
| partOfCluster | Server | Cluster |
| inRow | Server | Row |
| runsWorkload | Server | Workload |
| cooledBy | Row | CoolingSystem |
| affectedFacility | Incident | Facility |
| affectedRow | Incident | Row |
| triggeredBy | Incident | WeatherEvent |
| contributingFactor | Incident | Server |
| hasActionItem | Incident | ActionItem |
| ownedBy | ActionItem | Person |
| trackedAs | ActionItem | Experiment |
| compares | Experiment | CoolingConfiguration |
| measures | Document | Metric |
| tradesOff | CoolingConfiguration | Metric |
| relatedTo | Experiment | Experiment |
| flagsServer | EnergyReport | Server |
| targets | SustainabilityTarget | Facility |
| reportsOn | WaterReport | SustainabilityTarget |
| decides | Decision | Recommendation |
| movesWorkloadTo | Decision | Server |
| powersDown | Decision | Server |
| informedBy | Decision | Document |
| participant | Document | Person |
| hasRole | Person | Role |

## Named instances

| Name | Type |
|---|---|
| DataCore | Organization |
| DC-01 | Facility |
| DC-02 | Facility |
| DC-03 | Facility |
| Phoenix | Location |
| Oregon | Location |
| Texas | Location |
| High_water_stress | WaterStressLevel |
| Medium_water_stress | WaterStressLevel |
| Low_water_stress | WaterStressLevel |
| Evaporative_water_cooling | CoolingSystem |
| Air_cooling | CoolingSystem |
| Hybrid_cooling | CoolingSystem |
| Configuration_A | CoolingConfiguration |
| Configuration_B | CoolingConfiguration |
| PHX-AI-C3 | Cluster |
| Row_C | Row |
| Row_D | Row |
| phx-ai-301 | Server |
| phx-ai-302 | Server |
| phx-ai-303 | Server |
| phx-ai-304 | Server |
| phx-ai-305 | Server |
| phx-ai-306 | Server |
| tx-gen-202 | Server |
| AI_training | Workload |
| AI_inference | Workload |
| Batch_inference | Workload |
| General_compute | Workload |
| Cloud_storage | Workload |
| July_2026_heat_wave | WeatherEvent |
| INC-2041 | Incident |
| EXP-017 | Experiment |
| EXP-009 | Experiment |
| DEC-031 | Decision |
| Q3_2026_Energy_Report | EnergyReport |
| Q3_2026_Water_Report | WaterReport |
| DC-01_WUE_target | SustainabilityTarget |
| WUE | Metric |
| PUE | Metric |
| IT_energy | Metric |
| Cooling_energy | Metric |
| Maya_Chen | Person |
| Raj_Patel | Person |
| Tom_Becker | Person |
| Lena_Ortiz | Person |
| Facilities_Lead | Role |
| Infrastructure_Engineer | Role |
| Site_Lead | Role |
| Sustainability_Manager | Role |
