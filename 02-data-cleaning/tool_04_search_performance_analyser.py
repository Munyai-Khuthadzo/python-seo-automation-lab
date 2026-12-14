import pandas as pd 

current = pd.read_csv("datasets/sample_gsc_current.csv")
previous = pd.read_csv("datasets/sample_gsc_previous.csv")

print('GSC Curent and Previous data:')
print('GSC Current:',current.shape)
print('GSC Previous:',previous.shape)



def calculate_ctr(table):
    return (table["clicks"] / table["impressions"] * 100).round(2)

previous["ctr"] = calculate_ctr(previous)
current["ctr"] = calculate_ctr(current)
print('\nTables with ctr col:')
print(previous)
print(current)

print('\nMerged table for comaparison')
comparison =pd.merge(previous, current, on="url", suffixes=("_prev", "_curr"))
print(comparison[["url", "clicks_prev", "clicks_curr"]])

comparison["clicks_change"] = comparison["clicks_curr"] - comparison["clicks_prev"]
print('\nClicks Comparison:')
print(comparison[["url","clicks_prev", "clicks_curr", "clicks_change"]])

comparison["clicks_change_pct"] = (comparison["clicks_change"] / comparison["clicks_prev"]*100).round(2)
print('\nClicks change in percent:')
print(comparison[["url","clicks_change","clicks_change_pct"]])


print('\nPage(s) with high impresion and low ctr:')
print(comparison[(comparison["impressions_curr"] >= 1000) & (comparison["ctr_curr"] < 2)][["url","impressions_curr", "ctr_curr", "position_curr"]])

needs_attention = comparison[(comparison["impressions_curr"] >= 1000) & (comparison["ctr_curr"] < 2)]
print('\nCounting row with High impressions & low ctr:')
print('Row count:',len(needs_attention))

losing_clicks = comparison[comparison["clicks_change_pct"] <= -20]
print('\nPage(s) losing clicks:')
print(losing_clicks[["url", "clicks_change", "clicks_change_pct"]])

comparison["high_impr_low_ctr"] = (comparison["impressions_curr"] >= 1000) & (comparison["ctr_curr"] < 2)

comparison["lost_20pct_clicks"] =  comparison["clicks_change_pct"] <= -20

print(comparison[["url", "high_impr_low_ctr", "lost_20pct_clicks"]])


report_path = "datasets/search_performance_report.csv"
comparison.to_csv(report_path,index=False,encoding="utf-8")

print(f"File successfully saved at: {report_path}, you can find it there.")