# Python SEO Automation Lab
Learning Python is worth it because it will help me move beyond simply using existing SEO tools to building my own solutions. I want to automate repetitive tasks, collect and analyse data through APIs, perform keyword research, conduct technical SEO audits, and develop tools that reduce my dependence on expensive platforms like Semrush and Ahrefs. Combined with my SQL and SEO knowledge, Python will allow me to work with larger datasets, build more sophisticated workflows, and eventually integrate AI and NLP into SEO processes. Ultimately, I want to become a technical SEO specialist who can not only identify problems but also build practical, data-driven solutions to solve them.

## Tool 01: SEO Data Inspector

A Python tool that reads a CSV file of pages and checks its quality. It reports the number of rows and columns, finds rows with empty fields, flags duplicate URLs, and saves an inspection report as a text file.

### How to run
From the project folder, with the virtual environment active:
python 01-foundations/tool_01_seo_data_inspector.py

The tool reads `datasets/sample_pages.csv` and writes its report to `datasets/inspection_report.txt`.

### Example output
```
Empty fields in: https://example.com/services
Empty fields in: https://example.com/blog
Duplicate URL: https://example.com/about
File saved successfully at: datasets/inspection_report.txt
```
### Known limit

The tool splits each line at commas, so a field with a comma inside quotation marks is split wrongly. This is fixed later with pandas.

### Notes
The sample data is made up. No private client data is stored in this repository.

## Tool 02: Keyword Cleaner
A Python tool that cleans a messy keyword CSV file with pandas. It normalises capital letters, hyphens, punctuation and extra spaces, so that keywords which look the same become identical. It then removes the duplicates and saves a new clean file. The original file is never changed.

### How to run
Install the required packages first (this installs pandas):
```
pip install -r requirements.txt
```
Then, from the project folder with the virtual environment active:
```
python 02-data-cleaning/tool_02_keyword_cleaner.py
```
The tool reads `datasets/messy_keywords.csv` and writes the cleaned keywords to `datasets/clean_keywords.csv`.

### Example output
```
Data shape: (10, 2)
                    keyword           keyword_clean
0     Technical SEO Audit       technical seo audit
1       technical seo audit     technical seo audit
2          KEYWORD RESEARCH        keyword research
3        keyword   research        keyword research
4          Core Web Vitals!         core web vitals
5           core web vitals         core web vitals
6             link-building           link building
7             Link Building           link building
8            seo, explained           seo explained
9  local seo (south africa)  local seo south africa

Duplicates: 4

 Unique data (6, 3)
Clean file saved successfully at: datasets/clean_keywords.csv
```

### Known limit
When duplicate keywords have different search volumes, the tool keeps only the first row and drops the others. The volumes are not added together, so the dropped volume is missing from the clean file. The original file is not changed.

## Tool 03: SEO Dataset Merger
A Python tool that combines a crawl export, a Search Console export and a GA4 export into one table. Because tools write URLs differently (for example `/blog` and `/blog/`), it first builds a normalised `url_key` column and joins the files on that, keeping the original `url` column untouched. It reports how many pages are missing from Search Console and from GA4, and saves the combined table as a CSV file.

### How to run

Install the required packages first (this installs pandas):

```
pip install -r requirements.txt
```

Then, from the project folder with the virtual environment active:

```
python 02-data-cleaning/tool_03_dataset_merger.py
```

The tool reads `datasets/sample_crawl.csv`, `datasets/sample_gsc.csv` and `datasets/sample_ga4.csv`, and writes the combined table to `datasets/merged_dataset.csv`.

### Example output
```
Merged 3 files results:
         url  status_code     title    url_key  clicks  impressions  sessions  conversions
0          /          200      Home          /   120.0       2400.0     100.0          5.0
1     /about          200  About Us     /about    45.0        900.0      40.0          1.0
2      /blog          200      Blog      /blog   300.0       7200.0     260.0          9.0
3  /services          200  Services  /services    60.0       1500.0      55.0          4.0
4  /old-page          404  Old Page  /old-page     NaN          NaN       NaN          NaN
5   /pricing          301   Pricing   /pricing     NaN          NaN      30.0          3.0

Reportings:
Pages missing on GSC: 2
Pages missing on GA4: 1
File successfully saved at datasets/merged_dataset.csv
```

### Known limit

The tool only normalises one difference between URLs, the trailing slash. Other differences, such as capital letters, extra spaces, `http` versus `https`, `www` or query strings like `?page=2`, are not handled, so the same page written differently in two files would still fail to match and show as missing.

## Tool 04: Search Performance Analyser
A Python tool that compares two periods of Search Console data (previous and current). It calculates the click-through rate (CTR) for each period, merges the two tables, and works out the change in clicks and the percentage change for each page. It then flags two kinds of page as `True` or `False` columns: pages with 1000 or more impressions and a CTR below 2%, and pages that lost 20% or more of their clicks. The full comparison is saved as a CSV file.

### How to run

Install the required packages first (this installs pandas):

```
pip install -r requirements.txt
```

Then, from the project folder with the virtual environment active:

```
python 02-data-cleaning/tool_04_search_performance_analyser.py
```

The tool reads `datasets/sample_gsc_previous.csv` and `datasets/sample_gsc_current.csv`, and writes the comparison to `datasets/search_performance_report.csv`.

### Example output

```
Page(s) with high impression and low ctr:
        url  impressions_curr  ctr_curr  position_curr
4  /pricing              4200      0.71           10.4

Counting row with High impressions & low ctr:
Row count: 1

Page(s) losing clicks:
         url  clicks_change  clicks_change_pct
0          /            -30             -20.00
1     /about            -15             -25.00
3  /services            -30             -33.33
4   /pricing            -10             -25.00
File successfully saved at: datasets/search_performance_report.csv, you can find it there.
```
### What this tells us
This is sample data. The `/pricing` page was shown 4200 times but has a CTR of only 0.71% at an average position of 10.4, close to the bottom of page one or the top of page two. At that position a low CTR is expected, so the first priority is to improve its ranking: check that the page matches the search intent of its queries and makes buying easy, since a pricing page is likely a revenue page. Four of the six pages lost 20% or more of their clicks, so the next step is to find out why. The impressions and CTR columns in the report show whether a page was shown less or clicked less, and the cause could be seasonality, a competitor, a Google update or a change in search intent.

### Known limit
The tool merges the two periods with the default join, so a page that appears in only one period (for example a new page, or one that disappeared from search) is left out of the comparison. Those pages are not surfaced, even though they may need attention. The thresholds (1000 impressions, 2% CTR and a 20% loss of clicks) are also fixed in the code and may need adjusting for a real site.