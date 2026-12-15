---
title: Where MUNI Loses Time
---

# Where MUNI Loses Time

### Exploring Transit Reliability and Transportation Equity in San Francisco

**CY PLAN 101 | Group 16 | Track B | Fall 2026**

## Introduction

The San Francisco Municipal Railway, or Muni, is the primary public transit system within the city. It operates bus routes, a light rail system, cable car lines, and a street car line. When service runs slower expected, every trip becomes less reliable, and users run the risk of arriving late for school, work, and special events. 

The people most affected are riders with the fewest alternatives. Individuals without a car cannot easily switch to driving, and workers with a set work schedule cannot afford to be late.

With Muni facing annual deficits of over $300 million, there is real concern of where and how to spend any new revenue, affecting the reliability of certain stops in areas where this reliability affects people's livelihood. This is seen through Muni Forward, wit ha focus on speed, reliability, and safety. The goal is to showcase to Muni service planners and other important figures which specific areas need the most support in increasing reliability. It also points out a possibly equity problem, highlighting whether the longest delays fall in neighborhoods with lower incomes/fewer cars.

## Research Question
Where does Muni lose time and who is most affected? Which segments of Muni service in San Francisco run slower than scheduled on weekdays in March 2025, how does that vary across four times of day, and are delays larger near transit-dependent neighborhoods (those with lower incomes, fewer cars, or a higher share of transit commuters)?

We study weekday Muni bus and light-rail service in San Francisco during March 2025, using the segment between two consecutive stops as our unit and comparing four times of day. Neighborhood data describe the residents near a stop, not the riders on board, so they show where reliability problems may matter most but not who was affected.

## Scale
We measured neighborhoods with 2024 census tracts and a 400m circle around each stop, averaging tract values by the share of each tract inside the circle and compared it with March 2025 Muni data. Changing the groups, circle radius, or time cutoffs. With different scales and/or boundaries, the outcome could change which areas look most affected, and the relationship between delay and income could strengthen or weaken.

## Data Sources and Cleaning

### Sources

The first data source we use is the 511 SF Bay historical transit feed for March 2025. We use stop_observations.txt, which gives scheduled and observed arrival and departure times for each Muni stop visit, and stops.txt for stop locations. The second is the 2024 American Community Survey (ACS)
five-year estimates for San Francisco census tracts: median household income, the percentage of households without a vehicle, and the percentage of workers who commute by public transit. Tract boundaries came from pygris.

### Muni cleaning

We worked with segments, which we define as the period between two consecutive stops on the same trip, where a segment's delay is its observed minus scheduled travel time. We first kept only Muni rows, removing about 55% of the data discussing other operators. We then  removed 28.4% of the data to only include March 2025 weekdays, because weekend service follows different schedules and one month of weekdays keeps conditions comparable.
## Methods

Add methodology, spatial joins, aggregation, and CRS here.

## Results and Analysis

### Temporal Delay Patterns

Substantial delays, defined as segment travel times exceeding scheduled travel times by at least 60 seconds, were most frequent during the PM peak (7.1%) and least frequent during the evening (4.9%). This suggests that MUNI reliability varies throughout the day, potentially reflecting differences in congestion and passenger demand.

![Delay frequency by time period](visualizations/figures/delay_frequency_by_period.png)

*Figure 1. Substantial delay frequency across four time periods. A bar chart allows direct comparison of reliability across time periods.*

<iframe src="visualizations/maps/stop_delay_by_period.html"
        width="100%" height="650"
        style="border:none;"
        title="Animated MUNI delay map">
</iframe>

*Figure 2. Geographic distribution of average segment delays. The time slider allows readers to examine how spatial delay patterns change throughout the day.*

### Household Income

While average segment delays showed no clear relationship with income, substantial delay frequency showed a difference. The lowest-income group experienced substantial delays in 6.30% of observations, compared to 5.62% in the highest-income group. However, delay frequencies nearly converged during the PM peak.

![Income and delay frequency](visualizations/figures/income_delay_frequency.png)

*Figure 3. Substantial delay frequency by stop-area income. A line chart illustrates how differences between income groups vary throughout the day.*

<iframe src="visualizations/maps/delay_layers_by_period.html"
        width="100%" height="650"
        style="border:none;"
        title="MUNI delays and neighborhood income">
</iframe>

*Figure 4. Average segment delays overlaid on census tract median household income. Interactive layers allow geographic comparison across time periods.*

### Household Vehicle Access

A more pronounced pattern emerged when examining household vehicle access. Substantial delays occurred 43.2% more frequently in the highest household-without-vehicles group compared to the lowest (7.05% vs. 4.93%). This pattern persisted across all four time periods.

![Vehicle access and delay frequency](visualizations/figures/vehicle_access_by_period_line.png)

*Figure 5. Substantial delay frequency by household vehicle access. The line chart shows the consistent ordering of groups throughout the day.*

### Delay Frequency and Severity

Our sensitivity analysis showed that the relative difference decreased from 52.56% at the 30-second threshold to 7.95% at the 120-second threshold. This may mean that the observed disparity is more pronounced at shorter delay thresholds.

![Delay threshold sensitivity](visualizations/figures/delay_threshold_sensitivity.png)

*Figure 6. Delay frequency across alternative thresholds. The line chart shows how differences between vehicle-access groups narrow as the threshold increases.*

Average positive delays were also longer in the highest household-without-vehicles group (39.55 seconds) than in the lowest group (32.22 seconds).

![Delay severity](visualizations/figures/delay_severity.png)

*Figure 7. Average positive delay by household vehicle access. A bar chart gives a direct comparison of delay severity.*

### Geographic Patterns and Transportation Equity

Potential equity hotspots were identified as stops within both the top quarter of afternoon substantial delay frequency and the highest third of nearby household-without-vehicle percentages.

![Potential transportation equity hotspots](visualizations/figures/pm_equity_hotspots_final.png)

*Figure 8. Potential transportation equity hotspots during the PM peak. The map highlights locations where frequent delays overlap with lower household vehicle access.*

It is interesting to see how these hotspots appear concentrated around Downtown and Market Street, despite extensive transit coverage. Higher transit activity, congestion, and route characteristics may partly explain this pattern though.

Overall, household vehicle access shows a clearer relationship with MUNI delay frequency than neighborhood income. Areas with lower household vehicle access experience more frequent substantial delays across all four time periods, as well as longer average positive delays. However, these disparities diminish when examining more extreme delays. The geographic concentration of potential equity hotspots suggests that transit reliability improvements along Downtown and Market Street corridors may need further investigation. These findings show potential transportation equity concerns but do not establish causation or measure individual riders' experiences.
**Data sources for Figures 1–8:** 511 historical transit data (March 2025 weekdays) and, where applicable, 2024 ACS five-year estimates.

## Limitations and Future Work

Add limitations and future research questions here.

## Reproducibility

Explain repository structure, dependencies, and how to run the project.

## AI Disclosure

Describe the use of generative AI.

## References

Add data sources and references here.