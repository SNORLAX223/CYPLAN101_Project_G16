---
title: Where MUNI Loses Time
---

# Where MUNI Loses Time

### Exploring Transit Reliability and Transportation Equity in San Francisco

**CY PLAN 101 | Group 16 | Track B | Fall 2026**

## Introduction

The San Francisco Municipal Railway, or Muni, is the primary public transit system within the city. It operates bus routes, a light rail system, cable car lines, and a streetcar line. When service runs slower than expected, every trip becomes less reliable, and users run the risk of arriving late for school, work, and special events. 

The people most affected are riders with the fewest alternatives. Individuals without a car cannot easily switch to driving, and workers with a set work schedule cannot afford to be late.

Funding makes the question urgent. As one-time pandemic relief funding ran out, SFMTA faced a budget deficit of $307 million in fiscal year 2026–27 (SFMTA, "Bridging Our Budget Gap to Save Muni"). In November 2026, voters passed two transit revenue measures, Propositions H and RTM, so decisions about where to focus reliability improvements now matter. SFMTA's Muni Forward program, which aims for faster and more reliable service, is one way that money could be used. Our findings are meant to show Muni service planners and other city decision-makers which specific segments and times of day most need support to become more reliable. We also ask a possible equity question: whether the longest delays fall in neighborhoods with lower incomes or fewer cars.

We find that substantial delays, meaning segments that ran at least one minute slower than scheduled, are most frequent in the PM peak and are more common in areas where more households lack a car, while the link to neighborhood income is weaker. These are patterns across neighborhoods, not proof about individual riders.

### Research Question
Where does Muni lose time and who is most affected? Which segments of Muni service in San Francisco run slower than scheduled on weekdays in March 2025, how does that vary across four times of day, and are delays larger near transit-dependent neighborhoods (those with lower incomes, fewer cars, or a higher share of transit commuters)?

We study weekday Muni bus and light-rail service in San Francisco during March 2025, using the segment between two consecutive stops as our unit and comparing four times of day. Neighborhood data describe the residents near a stop, not the riders on board, so they show where reliability problems may matter most but not who was affected.

### Scale/Boundaries (MAUP)
We measured neighborhoods with 2024 census tracts and a 400m circle around each stop, averaging tract values by the share of each tract inside the circle and compared it with March 2025 Muni data. Changing the groups, circle radius, or time cutoffs. With different scales and/or boundaries, the outcome could change which areas look most affected, and the relationship between delay and income could strengthen or weaken. Because of this, we treat the equity findings as a pattern rather than exact fact.

Sources

SFMTA. "Bridging Our Budget Gap to Save Muni." sfmta.com/bridging-our-budget-gap-save-muni

SFMTA. "The Bay Area Chooses Transit as Funding Measures Pass." Nov. 4, 2026. sfmta.com/blog/bay-area-chooses-transit-funding-measures-pass

SFMTA. "Muni Ridership Continues to Grow with Impressive May Increases." sfmta.com/blog/muni-ridership-continues-grow-impressive-may-increases

## Data Sources and Cleaning

### Muni Service and Travel Times

Our main source is the 511 SF Bay historical transit feed for March 2025. The primary file is stop_observations.txt for scheduled and observed stop times and stops.txt for stop coordinates.

Filtering to Muni kept 8,160,083 rows across 70 routes (removing ~55% of the raw feed). Observed arrival/departure times and to_stop_id had no missing entries, while the entire trip_start_time column being entirely empty, from_stop_id at trip orgins (220,269 rows), and 319 rows lacked scheduled arrival and departure times.

We then filtered to March 2025 weekdays (removing ~28.4% of Muni rows), dropped trip_start_time, and removed 41,099 duplicates of (service_date, trip_id, stop_sequence) visits (~0.7%), leaving 5,803,743 rows. After converting times to seconds since midnight and shifting consecutive rows within each trip-day to form segments, we dropped 157,691 rows (~2.7%) missing from_stop_id, obs_seg_s, or sched_seg_s, reflecting the trip-origin stops and the missing schedule timestamps. This leaves us with 5,646,052 candidate segments.

We dropped 2 rows where from_stop_id did not match the prior row's to_stop_id, required positive observed and scheduled segment times (obs_seg_s > 0, sched_seg_s > 0), and excluded extreme deviations (|delay_s| > 1,800 seconds, under 1% of candidate segments). Removing overnight segments outside our four daytime windows—AM peak (6–9 AM), midday (9 AM–3 PM), PM peak (3–7 PM), and evening (7–10 PM)—dropped roughly 13% of segments (748,014 before outlier filtering) and left 4,820,690 clean segments (944,799 AM peak, 1,863,512 midday, 1,272,828 PM peak, and 739,551 evening). Because observed timestamps are complete, missingness is unlikely to reflect GPS dropouts along specific corridors; trimming |delay_s| > 1,800 isolates recurring weekday performance from feed errors and major disruptions, though it slightly compresses both tails and can understate average delay during severe incidents.

### Neighborhood Information

Our second source is the 2024 American Community Survey (ACS) five-year estimates for San Francisco County, covering median household income, total and zero-vehicle households, and total and transit-commuting workers. We converted Census negative sentinel codes to NaN, replaced zero denominators with Nan when computing shares, and flagged top-coded tracts (median_household_income >= 250001).

Using 2024 pygris cartographic boundaries, all 242 mapped tracts matched the ACS table with valid geometries; two unpopulated water tracts (9901 and 9902, with 0 households and 0 workers) had no boundary polygon. All 3,234 unique Muni stops in the cleaned segments matched stops.txt with valid San Francisco coordinates. Weighting intersecting tract counts by each tract's area share inside a 400-meter stop buffer (EPSG:32610) and excluding missing-income tracts from both numerator and denominator yielded 3,232 stops with valid vehicle-free and transit-commute shares and 3,226 with valid avg_median_income:   Zero-household buffers (2 stops): Legion Of Honor (14873, 14874) has 0 estimated households in its buffer, leaving all three measures as NaN.Suppressed tract income (6 stops): Evans Ave & Selby St (14562, 17286), Third Street & Marin St (17353, 17364), and Third St & Marin St (17377, 17378) have ~32.0 estimated households and valid shares (19.3% zero-vehicle, 9.1% transit commute), but NaN income because intersecting Census Tract 9809 (238 households) lacks published median income.

Leaving these 8 stops (under 0.25% of the total) as NaN avoids fabricated values and is unlikely to shift citywide results, though demographic comparisons reflect populated residential catchments rather than parkland or industrial edges, and top-coded tracts (>= $250,001) slightly compress upper-end income dispersion.
 
## Methods

#Unit of analysis. Each observation is one Muni segment, the trip between two consecutive stops, on one weekday trip in March 2025. For each segment we calculated delay as observed travel time minus scheduled travel time (delay_s = obs_seg_s - sched_seg_s). We assigned every segment to one of four time periods based on its departure time: AM peak (6–9 AM), midday (9 AM–3 PM), PM peak (3–7 PM), and evening (7–10 PM).

#Reliability measures. A segment counts as having a substantial delay if it ran at least 60 seconds slower than scheduled. Delay frequency is the share of segment observations that meet this threshold. To check how sensitive our results are to this cutoff, we repeated the analysis at 30 and 120 seconds. We also measured delay severity as the average positive delay, where segments that ran early or on time count as zero.

#Aggregation. We grouped segments by route, direction, from-stop, to-stop, and time period. For each group we calculated the number of observations, the number of service days, the mean and median delay, the 90th-percentile delay, and the counts above each threshold. For maps and neighborhood comparisons, we then aggregated these results to the departure stop (from_stop_id) for each time period.

#Spatial joins and CRS. We projected stops and 2024 census tracts to EPSG:32610 (UTM Zone 10N) so that distances and areas are measured in meters. Around each stop we drew a 400-meter buffer and intersected it with the tracts. Each tract's household and worker counts were weighted by the share of the tract's area that falls inside the buffer. This produced stop-level estimates of median household income, the percent of households without a vehicle, and the percent of workers who commute by transit.

#Group comparisons. We split stops into terciles (Low / Medium / High) by buffer-weighted median household income and, separately, by the share of households without a vehicle. We then compared delay frequency and severity across these groups for each time period. Equity hotspots are stops that fall in both the top quarter of PM-peak delay frequency and the highest tercile of households without a vehicle. These comparisons are descriptive. We did not fit a causal or regression model.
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

Used AI to combine the data exploration notebooks into main.ipynb

## References

Add data sources and references here.
