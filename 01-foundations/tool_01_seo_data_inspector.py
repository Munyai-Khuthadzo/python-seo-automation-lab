


try:
    with open("datasets/sample_pages.csv", encoding="utf-8") as f:
        text = f.read()
except FileNotFoundError:
    print('File not found. Check the path.')
    exit()

lines = text.splitlines()

header = lines[0].split(",")

data_lines = lines[1:]

seen_urls = []

empty_rows = 0 
duplicate_urls = 0


for row in data_lines:
    fields = row.split(",")
    if "" in fields:
        empty_rows+=1
        print('Empty fields in:', fields[0])

    url =  fields[0]
    if url in seen_urls:
        duplicate_urls+=1
        print('Duplicate URL:',url)
    else:
        seen_urls.append(url)


column_number = len(header)
data_rows = len(data_lines)
report_path = "datasets/inspection_report.txt"

with open(report_path, "w", encoding="utf-8") as f:
    f.write(f"Data rows: {data_rows}\n")
    f.write(f"Data columns: {column_number}\n")
    f.write(f"Empty rows: {empty_rows}\n")
    f.write(f"Duplicates: {duplicate_urls}\n")
    f.write("End of report\n")

print(f"File saved successfully at: {report_path}")