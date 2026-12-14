---
title: Where MUNI Loses Time
---

# Where MUNI Loses Time

### Exploring Transit Reliability and Transportation Equity in San Francisco

**CY PLAN 101 | Group 16 | Track B | Fall 2026**

## Introduction

Add introduction and research question here.

## Data Sources and Cleaning

Add data sources, cleaning decisions, and dark data analysis here.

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