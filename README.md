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
Then, from the project folder with the virtual environment active:`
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