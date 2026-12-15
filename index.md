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
We measured neighborhoods with 2024 census tracts and a 400m circle around each stop, averaging tract values by the share of each tract inside the circle and compared it with March 2025 Muni data. Changing the tract groupings, circle radius, or time cutoffs could change which areas look most affected, and the relationship between delay and income could strengthen or weaken. Because of this, we treat the equity findings as a pattern rather than exact fact.

Sources

SFMTA. "Bridging Our Budget Gap to Save Muni." sfmta.com/bridging-our-budget-gap-save-muni

SFMTA. "The Bay Area Chooses Transit as Funding Measures Pass." Nov. 4, 2026. sfmta.com/blog/bay-area-chooses-transit-funding-measures-pass

SFMTA. "Muni Ridership Continues to Grow with Impressive May Increases." sfmta.com/blog/muni-ridership-continues-grow-impressive-may-increases

## Data Sources and Cleaning

### Muni Service and Travel Times

Our main source is the 511 SF Bay historical transit feed for March 2025. The primary file is stop_observations.txt for scheduled and observed stop times and stops.txt for stop coordinates. Rather than applying blanket listwise deletion across all columns, we dropped the completely empty column outright and limited row removals to records that fell outside our study scope or could not produce a valid consecutive-stop segment:

1. Filter to Muni (agency_id containing SF): Kept 8,160,083 rows across 70 routes (removing ~55% of the raw feed). Observed arrival/departure times and to_stop_id had no missing entries; missingness was confined to trip_start_time (all 8,160,083 rows), from_stop_id at trip origins (220,269 rows), and 319 rows lacking scheduled arrival and departure times.

2. Filter to March 2025 weekdays and drop trip_start_time: Removed ~28.4% of Muni rows falling on weekends or outside March 2025, and dropped the completely empty trip_start_time column. Keeping weekends with a flag would combine lower-frequency leisure timetables with weekday commute patterns, while deleting rows missing trip_start_time would have emptied the table.

3. Duplicates (service_date, trip_id, stop_sequence): Removed 41,099 duplicate stop visits (~0.7%), leaving 5,803,743 rows. Leaving duplicates in place would double-count segments on repeated feed uploads, whereas averaging duplicate timestamps would alter raw records for a minor share of rows.

4. Convert timestamps to seconds and form consecutive segments: After converting times to seconds since midnight and shifting consecutive rows within each trip-day, we dropped 157,691 rows (~2.7%) missing from_stop_id, obs_seg_s, or sched_seg_s (trip-origin stops with no preceding stop and rows lacking scheduled timestamps—an instance of DD-Type 1: Data We Know Are Missing), leaving 5,646,052 candidate segments. Imputing missing scheduled or observed times from neighboring stops or route medians would fabricate the delay outcome itself, and keeping unpairable rows with a flag cannot yield a segment travel time.

5. Drop stop-chain mismatches: Removed 2 rows where from_stop_id did not match the prior row's to_stop_id. Keeping them with a flag or dividing elapsed time across the gap would blend multi-stop runs into single-segment durations.

6. Require positive segment times and trim extreme deviations: Kept only segments with obs_seg_s > 0, sched_seg_s > 0, and |delay_s| <= 1,800 seconds (removing non-positive travel times and deviations beyond 30 minutes, under 1% of candidate segments). Non-positive travel times reflect clock or sequence errors rather than vehicle movement; winsorizing deviations at ±1,800 seconds or keeping them flagged would either invent capped delays or let rare feed glitches and major disruptions pull weekday averages, though trimming compresses both tails and can understate delay during severe incidents.

7. Restrict to four daytime windows: Removed overnight segments (other, 10 PM–6 AM; 748,014 rows prior to outlier filtering, ~13% of candidate segments) to leave 4,820,690 clean segments: 944,799 AM peak (6–9 AM), 1,863,512 midday (9 AM–3 PM), 1,272,828 PM peak (3–7 PM), and 739,551 evening (7–10 PM). Including sparse owl trips alongside daytime service would blend overnight operating conditions into weekday commute and midday comparisons.

There are many types of dark data to apply to our analysis. For Type 1, including missing scheduled timestamps and unavailable census income estimates, which may underrepresent certain locations. Type 3 shows up from restricting observations to weekdays and excluding overnight service and extreme delays which may potentially understate large disruptions. Type 5 shows up through the unavailability of passenger level demographics and ridership counts which prevents us from seeing who exactly experiences delays. Types 7 and 15 limit the generalizability of our analysis further than March 2025 due to seasonal variation or changes in service.
### Neighborhood Information

Our second source is the 2024 American Community Survey (ACS) five-year estimates for San Francisco County, covering median household income, total and zero-vehicle households, and total and transit-commuting workers. We converted Census negative sentinel codes to NaN, replaced zero denominators with Nan when computing shares, and flagged top-coded tracts (median_household_income >= 250001).

Using 2024 pygris cartographic boundaries, all 242 mapped tracts matched the ACS table with valid geometries; two unpopulated water tracts (9901 and 9902, with 0 households and 0 workers) had no boundary polygon. All 3,234 unique Muni stops in the cleaned segments matched stops.txt with valid San Francisco coordinates. Weighting intersecting tract counts by each tract's area share inside a 400-meter stop buffer (EPSG:32610) and excluding missing-income tracts from both numerator and denominator yielded 3,232 stops with valid vehicle-free and transit-commute shares and 3,226 with valid avg_median_income:   Zero-household buffers (2 stops): Legion Of Honor (14873, 14874) has 0 estimated households in its buffer, leaving all three measures as NaN.Suppressed tract income (6 stops): Evans Ave & Selby St (14562, 17286), Third Street & Marin St (17353, 17364), and Third St & Marin St (17377, 17378) have ~32.0 estimated households and valid shares (19.3% zero-vehicle, 9.1% transit commute), but NaN income because intersecting Census Tract 9809 (238 households) lacks published median income.

Leaving these 8 stops (under 0.25% of the total) as NaN avoids fabricated values and is unlikely to shift citywide results, though demographic comparisons reflect populated residential catchments rather than parkland or industrial edges, and top-coded tracts (>= $250,001) slightly compress upper-end income dispersion.
 
## Methods

We treated each segment, the stretch between two back-to-back stops on single weekday trip, as one observation. For every segment, delay is just the observed travel time minus the scheduled travel time. We sorted segments into four parts of the day based on when they started: AM peak (6–9 AM), midday (9 AM–3 PM), PM peak (3–7 PM), and evening (7–10 PM).

We counted the segment as "substantial delay" if it ran at least 60 seconds slower than scheduled. Delay frequency is the percent of segment trips that crossed that line. Because 60 seconds is a judgment call, we reran the numbers at 30 and 120 seconds to see if the patterns held up. To measure delay severity, we calculated the average positive delay among segments that took longer than scheduled.

Next, we grouped segments by route, direction, start stop, end stop, and time period. For each group we calculated how many trips we had, how many days they covered, the mean, median, and 90th-percentile delay, and how many trips went over each threshold. For the maps and neighborhood comparisons, we rolled these results up to the stop where each segment starts.

To connect stops to neighborhoods, we projected everything to UTM Zone 10N (EPSG:32610) so distances would be in meters, then drew a 400 m circle around each stop. Each census tract that overlapped a circle contributed based on how much of its area fell inside it. This gave each stop an estimated median income, share of households without a car, and share of workers who take transit to work.

Finally, we split stops into three equal-sized groups (low, medium, high) twice: once by income and once by the share of households without a car. Then we compared delay frequency and severity across those groups for each time period. We labeled a stop an "equity hotspot" if it was in the top 25% for PM peak delay frequency and in the highest third for households without a car. These comparisons are descriptive. We didn't run a regression or try to prove cause and effect.

## Results and Analysis

### Temporal Delay Patterns

Substantial delays, defined as segment travel times exceeding scheduled travel times by at least 60 seconds, were most frequent during the PM peak (7.1%) and least frequent during the evening (4.9%). This may mean that MUNI reliability varies throughout the day, potentially reflecting differences in congestion and passenger demand.

![Delay frequency by time period](visualizations/figures/delay_frequency_by_period.png)

*Figure 1. Substantial delay frequency across four time periods. A bar chart allows direct comparison of reliability across time periods.*

<iframe src="visualizations/maps/stop_delay_by_period.html"
        width="100%" height="650"
        style="border:none;"
        title="Animated MUNI delay map">
</iframe>

*Figure 2. Geographic distribution of average segment delays. The time slider allows readers to examine how spatial delay patterns change throughout the day.*

### Household Income

Average segment delays showed no clear relationship with income but substantial delay frequency showed a difference. The lowest-income group experienced substantial delays in 6.30% of observations, compared to 5.62% in the highest-income group. However, delay frequencies nearly converged during the PM peak.

![Income and delay frequency](visualizations/figures/income_delay_frequency.png)

*Figure 3. Substantial delay frequency by stop-area income. A line chart shows how differences between income groups vary throughout the day.*

<iframe src="visualizations/maps/delay_layers_by_period.html"
        width="100%" height="650"
        style="border:none;"
        title="MUNI delays and neighborhood income">
</iframe>

*Figure 4. Average segment delays overlaid on census tract median household income. Interactive layers allow geographic comparison across time periods.*

### Household Vehicle Access

A more noticeable pattern showed when looking at household vehicle access. Substantial delays occurred 43.2% more frequently in the highest household-without-vehicles group compared to the lowest (7.05% vs. 4.93%). This pattern persisted across all four time periods.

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

Overall, household vehicle access shows a clearer relationship with MUNI delay frequency than neighborhood income. Areas with lower household vehicle access experience more frequent substantial delays across all four time periods, as well as longer average positive delays. These disparities diminish though when examining more extreme delays. The geographic concentration of potential equity hotspots may mean that transit reliability improvements along Downtown and Market Street corridors may need further investigation. These findings show potential transportation equity concerns but do not establish causation or measure individual experiences.
**Data sources for Figures 1–8:** 511 historical transit data (March 2025 weekdays) and, where applicable, 2024 ACS five-year estimates.

## Limitations and Future Work

- **One month of data** We only looked at weekdays in March 2025, so our results might not carry over to weekends, other times of year,or service changes made after that
- **Neighbors aren't necessarily riders** Census data tells us about the people who live near a stop, not the people actually on the bus. A stop in a low-car area could mostly serve commuters coming from somewhere else, so our equity findings are about places, not individual riders
- **Our choices shape the results** The 400 m circle, the assumption that people are spread evenly across each tract, and the three-group split were all our choices. A different radius or different groups could shift which areas look the most affected
- **Delay depends on the schedule** We measured delay against the schedule. If a segment's schedule already builds in extra time, a slow trip can still look on time. Dropping trips that were off by more than 30 minutes also may have removed some real breakdowns
- **Other factors overlap** Many of the low-car-access stops are Downtown and along Market Street, which are also the most congested parts of the city and have lots of routes and stops. Some of the pattern we found could come from those street conditions rather than from who lives nearby
- **What we'd do next** With more time, we use full year of data including weekends, add ridership counts so delays are weighted by how many people they affect, use regression to control for things like route type, stop density, and traffic, and check whether Muni Forward projects actually cut delays on the corridors they targeted

## Reproducibility

Everything runs from `main.ipynb` in the project root. It downloads and cleans the 511 transit data, pulls the 2024 ACS data and tract boundaries, builds the stop circles, and then runs `notebooks/combined_dataframe.ipynb` and `notebooks/final_analysis.ipynb`.

To run it yourself:

1. Clone the repo and run `pip install -r requirements.txt`.
2. Make a `.env` file in the project root with your `API_KEY` (from 511) and `CENSUS_API_KEY`.
3. Put the raw and processed data from our submission ZIP into the `data/` folder. We left the data off GitHub because it's over 50 MB.
4. Open `main.ipynb` and click **Kernel → Restart & Run All**. Charts get saved to `visualizations/figures/` and maps to `visualizations/maps/`.

All file paths are relative to the project root. The [README](https://github.com/SNORLAX223/CYPLAN101_Project_G16) shows the full folder layout.

## AI Disclosure

Generative AI was used to assist with Python syntax, code generation, and debugging. Each group member was responsible for reviewing, understanding, and verifying the generated code to ensure the accuracy of our analysis and results. We also used AI to combine the data exploration notebooks into main.ipynb. 

## References

- 511 SF Bay *Open Data: Historical GTFS Transit Data* (operator RG, March 2025) https://511.org/open-data
- U.S Census Bureau *American Community Survey 5-Year Estimates, 2024* (Tables B19013, B08201, B08301). https://api.census.gov/data/2024/acs/acs5
- U.S. Census Bureau. *Cartographic Boundary Files: Census Tracts, 2024*, accessed through the `pygris` Python package
- SFMTA "Bridging Our Budget Gap to Save Muni" https://www.sfmta.com/bridging-our-budget-gap-save-muni
- SFMTA "The Bay Area Chooses Transit as Funding Measures Pass" Nov. 4, 2026. https://www.sfmta.com/blog/bay-area-chooses-transit-funding-measures-pass
- SFMTA "Muni Ridership Continues to Grow with Impressive May Increases" https://www.sfmta.com/blog/muni-ridership-continues-grow-impressive-may-increases
- SFMTA *Muni Forward* https://www.sfmta.com/projects/muni-forward
