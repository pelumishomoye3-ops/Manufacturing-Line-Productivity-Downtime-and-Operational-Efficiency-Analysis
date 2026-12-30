# Manufacturing Line Productivity, Downtime and Operational Efficiency Analysis

## 

## Project overview

A soda bottling company wants to know how efficiently its production line runs and what causes delays. I analysed 38 production batches (29 August to 3 September 2024) to measure efficiency, find the main downtime factors and compare operators and products. I prepared the data in Python and built a four-page Power BI dashboard.

## Business questions

1. How efficient is the line compared with the minimum expected production time?
2. Which downtime factors contribute most to delays?
3. Does performance differ across operators?
4. Are particular operators linked to specific operator-related errors?
5. Which products take longer relative to their minimum batch time?
6. What could reduce downtime and improve efficiency?

## Tools

* Python (pandas) in Jupyter Notebook: data inspection, cleaning and reshaping
* Power BI Desktop and DAX: data model, measures and dashboard

## Repository contents

|File|Description|
|-|-|
|`Manufacturing\_Line\_Productivity.xlsx`|Original workbook (four tables)|
|`data\_dictionary\_mlp.csv`|Data dictionary supplied with the assignment|
|`week8\_data\_prep.py`|Python script that checks, cleans and reshapes the data|
|`Week8\_Data\_Preparation.ipynb`|Notebook with the script's output|
|`fact\_batches.csv`|One row per batch, with actual duration, minimum time and excess time|
|`fact\_downtime.csv`|One row per batch and downtime factor (61 rows)|
|`dim\_products.csv`|Product details and minimum batch time|
|`dim\_factors.csv`|Downtime factors and operator-error flag|
|`Week8\_Dashboard.pbix`|Power BI dashboard file|
|`Week 8 dashboard pdf.pdf`|PDF export of the dashboard|
|`REPORT.docx`|Analytical report|
|`Week 8 Dashboard Presentation.pptx`|Presentation|

## Data preparation

1. Loaded the four sheets and checked for duplicates, missing values and unmatched IDs. I found none in the first three tables.
2. Calculated actual duration in minutes from start and end times. The formula handles batches that cross midnight.
3. Joined the Products table to get each batch's minimum batch time.
4. Calculated excess time as actual duration minus minimum batch time.
5. Reshaped the wide Line downtime table into one row per batch and factor.
6. Saved four clean CSV files.

**Assumptions**

* A blank downtime cell means no downtime was recorded. This is supported by the data: excess time equals recorded downtime in all 38 batches.
* A long-delay batch is one that took at least 1.5 times its minimum time. This cut-off is my own choice.
* I did not add downtime on top of actual duration, because the elapsed time already includes the delays.

## Definitions

* **Excess time** = actual duration minus minimum batch time
* **Production efficiency (%)** = total standard time / total actual time x 100

## How to reproduce

1. Put `Manufacturing\_Line\_Productivity.xlsx` and `week8\_data\_prep.py` in the same folder.
2. Install the requirements: `pip install pandas openpyxl`
3. Run `python week8\_data\_prep.py`, or `%run week8\_data\_prep.py` in Jupyter.
4. The script prints the data quality checks and creates the four CSV files.
5. Open `Week8\_Dashboard.pbix` in Power BI Desktop. If it asks for the data location, point it to the CSV files.

## Dashboard pages

1. **Production Overview:** batches, actual time, standard time, efficiency, downtime and the longest-delay batches
2. **Downtime Analysis:** downtime by factor, contribution percentages, frequency and distribution by product
3. **Operator Performance:** batches, efficiency, average excess time and operator-related downtime
4. **Product Performance:** volume, actual vs minimum time, efficiency and downtime

Each page has slicers for date, product and operator.

## Key findings

* Overall efficiency was **64.02%**: 3,858 actual minutes against 2,470 standard minutes.
* Total downtime was **1,388 minutes**, and it matched excess time in every batch.
* Machine adjustment (332 min), machine failure (254 min) and inventory shortage (225 min) caused **58.4%** of downtime.
* Operator-related factors made up 776 minutes (55.9%).
* Operator efficiency ranged from 60.9% to 66.8%. Machine adjustment was the top operator-related issue for Charlie, Dee and Dennis. For Mac it was batch change.
* Among products with more than one batch, CO-2L lost the most minutes per batch (55.4) and RB-600 had the lowest efficiency (61.9%).
* 21 of 38 batches took at least 1.5 times their minimum time.

## Recommendations

* Standard machine settings and setup checklists, starting with RB-600 and CO-2L
* Preventive maintenance, and a record of the cause of every machine failure
* Material checks before each batch starts
* Better planning of batch changes
* Batch code checks before production starts
* Several months of further downtime tracking before judging individual operators

## Limitations

* Only 38 batches over five production days, so the findings are not evidence of long-term performance.
* Operators handled different numbers of batches and products, so I do not rank them.
* Blank downtime cells are assumed to mean no downtime.
* OR-600 has a single batch, so its results are not reliable.
* The data shows where time was lost, not why.

