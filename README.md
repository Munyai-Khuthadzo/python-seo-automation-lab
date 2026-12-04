# Python SEO Automation Lab
Learning Python is worth it because it will help me move beyond simply using existing SEO tools to building my own solutions. I want to automate repetitive tasks, collect and analyse data through APIs, perform keyword research, conduct technical SEO audits, and develop tools that reduce my dependence on expensive platforms like Semrush and Ahrefs. Combined with my SQL and SEO knowledge, Python will allow me to work with larger datasets, build more sophisticated workflows, and eventually integrate AI and NLP into SEO processes. Ultimately, I want to become a technical SEO specialist who can not only identify problems but also build practical, data-driven solutions to solve them.

## Tool 01: SEO Data Inspector

A Python tool that reads a CSV file of pages and checks its quality. It reports the number of rows and columns, finds rows with empty fields, flags duplicate URLs, and saves an inspection report as a text file.

### How to run
From the project folder, with the virtual environment active:
python 01-foundations/tool_01_seo_data_inspector.py

The tool reads `datasets/sample_pages.csv` and writes its report to `datasets/inspection_report.txt`.

### Example output

Empty fields in: https://example.com/services
Empty fields in: https://example.com/blog
Duplicate URL: https://example.com/about
File saved successfully at: datasets/inspection_report.txt

### Known limit

The tool splits each line at commas, so a field with a comma inside quotation marks is split wrongly. This is fixed later with pandas.

### Notes
The sample data is made up. No private client data is stored in this repository.