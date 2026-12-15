---
title: Where Muni Loses Time
---

# Where Muni Loses Time

**San Francisco, March 2025 weekdays**  
CY PLAN 101, Group 16, Track B, Fall 2026

## Introduction

An extra minute between stops can mean missing a transfer. For a rider without a car, that missed connection may leave few ways to get to work on time. Where should San Francisco’s transit planners focus reliability improvements?

Where and when did Muni lose time between consecutive stops? How did delays vary with nearby income and vehicle access?

**Delays of a minute or more were most frequent in the afternoon. The gap between neighborhoods with more and fewer car-free households was widest in the evening.** San Francisco Municipal Transportation Agency planners should check both periods when reviewing service downtown and along Market Street.

## Data sources and cleaning

### From stop records to trips between stops

The March 2025 regional 511 SF Bay feed contained 18,153,805 stop records. Restricting the sample to Muni removed 9,993,722 records. Keeping March weekdays removed another 2,315,241. We removed 41,099 duplicate visits with the same service date, trip and stop sequence to avoid counting a vehicle twice.

After converting timestamps to seconds, we excluded 157,691 records missing a preceding stop or required times. Filling those gaps with estimates could distort measured delays. We dropped two mismatched stop pairs to avoid combining multiple segments.

We removed 95,299 observations with nonpositive travel times or schedule differences over 30 minutes in either direction. This screened out timing errors and focused the analysis on routine service, though it could hide real breakdowns. Excluding 730,061 observations outside our study hours left **4,820,690 segment observations** before grouping.

### Neighborhood estimates

We matched all 242 mapped San Francisco tracts to the 2024 American Community Survey (ACS) five-year estimates. Two unpopulated water tracts lacked boundaries. We treated negative Census codes as missing, left percentages undefined for zero denominators and flagged incomes reported at the upper limit.

All 3,234 stops matched the 511 stop file. Two stops near the Legion of Honor had no households within 400 meters. Six more lacked published income estimates. We kept these stops in service totals and excluded them only from comparisons requiring missing values.

### Dark data and potential bias

- **Type 1, known gaps.** Trip origins have no preceding segment, so we miss late departures at the start of a route. Capped incomes also compress differences among wealthy areas.
- **Type 2, unseen gaps.** Canceled or unreported trips may leave no record, making service look more reliable than riders experience.
- **Type 3, partial coverage.** March weekdays exclude weekend, overnight and seasonal patterns that could change which corridors rank highest.
- **Type 5, missing rider information.** Without passenger counts, a crowded bus and an empty one carry equal weight. We cannot estimate how many people lost time.

## Methods

### Measuring frequency and severity

We subtracted scheduled travel time from observed time between one stop’s departure and the next stop’s arrival. This isolates time lost along the segment. We grouped by scheduled departure so late trips stayed in their intended period.

We grouped observations by route, direction, stop pair and period. Requiring at least 30 observations across five or more service days limited the influence of isolated trips and left 17,182 groups.

We used `delay_frequency()` to calculate the share of observations at least one minute over schedule. We pooled counts before dividing so lightly served segments would not carry disproportionate weight.

We chose a minute as an easy benchmark for riders and tested alternatives at 30 and 120 seconds. To measure severity, we averaged positive delays so faster trips could not cancel out time lost.

### Connecting stops to neighborhoods

We chose UTM Zone 10N (EPSG:32610) for local distances in meters across San Francisco. A 400-meter circle approximates a short walk and includes nearby households across tract borders.

We intersected each circle with tracts using `gpd.overlay()`. Each tract contributed households and workers in proportion to its area inside the circle. We calculated the shares of households without vehicles and workers commuting by transit. We weighted tract median incomes by estimated households in tracts with income data.

As a check, we used a left spatial join (`gpd.sjoin`, predicate `within`) to locate stop points in census tracts. Of 12,655 stop-period records, 12,581 matched and 74 remained unmatched. Where both estimates existed, nearby income and the containing tract’s median were strongly correlated (r = 0.87).

Joining by starting stop preserved all 17,182 groups. We used `create_demographic_groups()` to divide unique stops into thirds separately by income and share of households without vehicles. Each stop counted once when setting the cutoffs, regardless of service frequency.

## Results

### When does Muni lose time?

Figure 1 compares the same one-minute cutoff across four periods.

![Substantial delays affected 5.3% of morning, 6.2% of midday, 7.1% of afternoon and 4.9% of evening observations.](visualizations/figures/delay_frequency_by_period.png)

*Figure 1. The bars compare one-minute delay rates across San Francisco on March 2025 weekdays (511 SF Bay).*

The rate rose from 5.27% in the morning (6–9 a.m.) to 6.23% at midday (9 a.m.–3 p.m.) and 7.13% in the afternoon (3–7 p.m.). It fell to 4.86% in the evening (7–10 p.m.).

Use the slider in Figure 2 to follow a familiar route.

<iframe src="visualizations/maps/stop_delay_by_period.html" width="100%" height="650" loading="lazy" title="Average Muni segment delay in minutes by starting stop and time period"></iframe>

*Figure 2. [Explore average delay by stop](visualizations/maps/stop_delay_by_period.html) across San Francisco on March 2025 weekdays (511 SF Bay).*

A near-zero average can hide delays when faster trips offset slower ones.

### Income differences narrowed in the afternoon

The widest income gap appeared at midday (Figure 3).

![Delay rates for the three income groups converge during the afternoon peak.](visualizations/figures/income_delay_frequency.png)

*Figure 3. Each line follows one income group across San Francisco’s March 2025 weekdays (511 and 2024 ACS).*

Overall, 6.30% of observations in the lowest-income third had substantial delays, compared with 5.62% in the highest. During the afternoon peak, those rates nearly converged at 7.20% and 7.09%.

Figure 4 shows how nearby stops compare within a tract.

<iframe src="visualizations/maps/delay_layers_by_period.html" width="100%" height="650" loading="lazy" title="Average segment delay in minutes over San Francisco tract median household income in dollars"></iframe>

*Figure 4. [Toggle time periods](visualizations/maps/delay_layers_by_period.html) over a continuous income scale that preserves differences between tracts (San Francisco, March 2025 weekdays, 511 and 2024 ACS).*

Income alone offers little guidance on where to prioritize peak service.

### Vehicle access showed a more consistent pattern

In every period, delays were more frequent near stops with a higher share of households without vehicles (Figure 5).

![Areas with more car-free households had higher one-minute delay rates in every period.](visualizations/figures/vehicle_access_by_period_line.png)

*Figure 5. The lines show how the vehicle-access gap changed across San Francisco’s March 2025 weekdays (511 and 2024 ACS).*

Overall, the highest third recorded a 7.05% delay rate versus 4.93% in the lowest, a **43.2% higher rate** using unrounded counts. The gap was widest in the evening (6.00% versus 3.71%), when citywide service looked most reliable. Would a missed evening transfer also mean a longer wait?

### How much time did vehicles lose?

Figure 6 tests whether the gap persists at different thresholds.

![The gap in delay frequency narrows as the cutoff rises from 30 to 120 seconds.](visualizations/figures/delay_threshold_sensitivity.png)

*Figure 6. The lines compare three delay cutoffs for the same vehicle-access groups (San Francisco, March 2025 weekdays, 511 and 2024 ACS).*

The relative gap fell from 52.56% at 30 seconds to 7.95% at two minutes. Looking only at long delays would miss much of this disparity.

Figure 7 compares how long delays lasted, including those under one minute.

![Average positive delay was 32.22, 32.41 and 39.55 seconds for the low, middle and high shares of car-free households.](visualizations/figures/delay_severity.png)

*Figure 7. Bars compare average seconds lost when a segment exceeded its schedule (San Francisco, March 2025 weekdays, 511 and 2024 ACS).*

Delayed segments in the highest third lost 39.55 seconds on average, about seven seconds more than the lowest third’s 32.22 seconds.

### Where should planners look first?

Figure 8 locates stops in the top quarter for afternoon delay frequency and the highest third for nearby households without vehicles.

![Red dots cluster downtown and along Market Street where frequent delays overlap with high shares of car-free households.](visualizations/figures/pm_equity_hotspots_final.png)

*Figure 8. Red points identify where both conditions overlap during San Francisco’s afternoon peak (March 2025 weekdays, 511 and 2024 ACS).*

## What this means for service planning

Many flagged stops cluster downtown and along Market Street (Figure 8). Planners could check which routes repeatedly lose time there and how often passengers miss connections.

Afternoon improvements could address the highest overall delay rate. An evening review could uncover problems that the daily average hides, especially around stops where fewer households have a car. We would compare missed transfer rates at those stops with rates elsewhere on the same routes.

## Limitations and future work

Nearby residents may not ride these routes. Congestion, route density or schedule padding could explain the pattern. Our comparisons are descriptive. We did not run a regression.

Our calculations assume households are spread evenly within tracts and omit ACS margins of error. Larger areas could hide local differences, while smaller buffers could change which stops qualify. This sensitivity to boundaries is the modifiable areal unit problem (MAUP). A full year of data, passenger counts and tests with different radii would show whether the same corridors remain priorities.

## Reproducibility

Clone the [project repository](https://github.com/SNORLAX223/CYPLAN101_Project_G16) and run `pip install -r requirements.txt`. Set `CENSUS_API_KEY` in a private `.env` file. Use the supplied 511 files in the folder specified by `GTFS_DIR` in `main.ipynb`, or set `API_KEY` for automatic download.

With internet access, open the root `main.ipynb` and select **Restart & Run All**. It runs `combined_dataframe.ipynb` and `final_analysis.ipynb` in `notebooks/`. Shared functions live in `analysis/utils.py`. Tables go to `data/processed/` and charts and maps to `visualizations/`.

## AI disclosure

We used generative AI to draft and review Python code, debug and combine notebooks, and draft and edit this report.

## References

- [511 SF Bay Open Data](https://511.org/open-data). March 2025 historical transit feed, operator RG, archive `2025-03-so`. We used `stop_observations.txt` and `stops.txt`.
- [U.S. Census Bureau, 2024 ACS five-year estimates](https://api.census.gov/data/2024/acs/acs5.html). Tables B19013, B08201 and B08301 for San Francisco County.
- [U.S. Census Bureau, cartographic boundary files](https://www.census.gov/geographies/mapping-files/time-series/geo/cartographic-boundary.html). 2024 census tracts, retrieved through `pygris`.
- Group 16. [Cleaning counts](https://github.com/SNORLAX223/CYPLAN101_Project_G16/blob/main/main.ipynb) and [analysis tables and figures](https://github.com/SNORLAX223/CYPLAN101_Project_G16/blob/main/notebooks/final_analysis.ipynb).
