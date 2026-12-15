---
title: Where MUNI Loses Time
---

# Where MUNI Loses Time

### Exploring Transit Reliability and Transportation Equity in San Francisco

**CY PLAN 101 | Group 16 | Track B | Fall 2026**

## Introduction

The San Francisco Municipal Railway, or Muni, is the primary public transit system within the city. When service runs slower than expected, every trip becomes less reliable, and users without an alternative run the risk of arriving late for school, work, and special events. 

In November 2026, voters passed two transit revenue measures, Propositions H and RTM, so decisions about where to focus reliability improvements now matter. SFMTA's Muni Forward program, which aims for faster and more reliable service, is one way that money could be used. Our findings are meant to show Muni service planners and other city decision-makers which specific segments and times of day most need support to become more reliable. We also ask a possible equity question: whether the longest delays fall in neighborhoods with lower incomes or fewer cars.

### Research Question
Where does Muni lose time and who is most affected? Which segments of Muni service in San Francisco run slower than scheduled on weekdays in March 2025, how does that vary across four times of day, and are delays larger near transit-dependent neighborhoods (those with lower incomes, fewer cars, or a higher share of transit commuters)?

### Scale/Boundaries (MAUP)
We measured neighborhoods with 2024 census tracts and a 400m circle around each stop, averaging tract values by the share of each tract inside the circle and compared it with March 2025 Muni data. Changing the tract groupings, circle radius, or time cutoffs could change which areas look most affected, and the relationship between delay and income could strengthen or weaken. Because of this, we treat the equity findings as a pattern rather than exact fact.

## Data Sources and Cleaning

### Muni Service and Travel Times

Our main source is the 511 SF Bay historical transit feed for March 2025, using stop_observations.txt and stops.txt. We did not impute missing values or keep incomplete rows with flags, because imputed times would fabricate the delay outcome itself. We dropped only records outside our scope or missing required fields:

1. ***Scope and duplicates:*** Of 18,153,805 raw rows, we kept Muni records, dropping 9,993,722 rows from other agencies. We then kept March weekdays, dropping 2,315,241 weekend and non-March rows, and removed 41,099 duplicate (service_date, trip_id, stop_sequence) rows. This left 5,803,743 stop records. We then removed 730,061 overnight segments that fell outside the four daytime periods defined in Methods.

2. ***Consecutive segments:*** After converting times to seconds since midnight, we dropped 157,691 rows (~2.7%) missing from_stop_id, obs_seg_s, or sched_seg_s (trip-origin stops with no preceding stop, and rows lacking scheduled timestamps). This left 5,646,052 candidate segments. A segment time cannot be computed without both endpoints.

3. ***Stop-chain mismatches:*** We removed 2 rows where from_stop_id did not match the prior row's to_stop_id, since they would blend multi-stop runs into one segment.

4. ***Invalid, extreme, and overnight segments:*** We kept only segments with obs_seg_s > 0, sched_seg_s > 0, and |delay_s| <= 1,800 seconds (30 minutes), removing 95,299 rows (1.7%). Non-positive times are clock or sequence errors, since a vehicle cannot reach the next stop in zero or negative time, and the cap focuses on systemic delay rather than one-off disruptions. We then kept only groups with at least 30 observations across at least 5 service days. The 209 dropped groups are rarely served segment-periods. The final dataset has 26.6% of the raw rows.
### Neighborhood Information

Our second source is the 2024 ACS five-year estimates for San Francisco County (median household income, total and zero-vehicle households, total and transit-commuting workers). We converted Census negative sentinel codes to NaN so they would not deflate income or counts, set zero denominators to NaN so shares are not divided by zero, and flagged top-coded tracts (median_household_income >= 250001) instead of using the "$250,000+" label.

All 242 mapped tracts (2024 pygris boundaries) matched the ACS table. Two unpopulated water tracts (9901, 9902) have no polygon. All 3,234 Muni stops in the cleaned segments matched stops.txt. We averaged tract values by each tract's area share inside a 400 m stop buffer (EPSG:32610), excluding missing-income tracts from both numerator and denominator. This yielded 3,232 stops with valid vehicle-free and transit-commute shares and 3,226 with valid income. The 8 stops (under 0.25%) left as NaN are 2 Legion of Honor stops with zero households in the buffer, and 6 stops whose tract (9809) has no published median income. We left them missing rather than fabricate values.

### Dark Data

- *Type 1 (known missing):* Dropped trip-origin and untimed rows, suppressed income in tract 9809, and top-coded incomes. Trip-origin rows are a larger share of short routes, and delay at the start of a route is not measured. Top-coding compresses upper-end income variation.
- *Type 2 (unknown missing):* Cancelled or unreported trips never enter the feed, and ACS margins of error are not reflected in our tract estimates. Both likely understate unreliability and overstate the precision of the neighborhood measures.
- *Type 3 (some cases):* We use only March 2025 weekdays, one county, and trimmed extreme delays, so results may understate major disruptions and do not generalize to other months or to nights and weekends.
- *Type 5 (missing what matters):* We lack ridership counts and rider demographics. Residents within 400 m stand in for riders, and zero-vehicle and transit-commute shares stand in for transit dependence, so we cannot see who actually experiences the delays.
 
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
