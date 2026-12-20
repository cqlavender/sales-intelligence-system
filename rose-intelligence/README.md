# Rose Intelligence | Kapit profit review

**Why did Kapit’s profit drop by 11.9% in 2023?**

Sales grew 12.2%, but Kapit kept less profit per sale. Office Machines earned 15,341.04 less despite higher sales, and Bookcases moved from profit to loss. Gains in Telephones and Communication partly offset those declines.

## Excel results

| Measure | 2022 | 2023 | Change |
|---|---:|---:|---:|
| Sales | 711,560.60 | 798,207.76 | +86,647.16 |
| Profit | 98,162.47 | 86,463.54 | −11,698.93 |
| Profit margin | 13.80% | 10.83% | −2.97 percentage points |
| Distinct orders | 293 | 274 | −19 |

## Where profit changed

| Subcategory | 2022 profit | 2023 profit | Change |
|---|---:|---:|---:|
| Office Machines | 46,120.12 | 30,779.08 | −15,341.04 |
| Bookcases | 6,031.86 | −3,944.47 | −9,976.33 |
| Telephones and Communication | 10,764.12 | 21,489.34 | +10,725.22 |
| All remaining subcategories combined | 35,246.37 | 38,139.59 | +2,893.22 |

## Recommended action

**Audit the 24 Office Machines order lines from 2023 first.** Sales rose from 148,433.22 to 182,790.64, but margin fell from 31.07% to 16.84%. Compare selling prices and costs by model before changing discounts. At unchanged 2023 sales, recovering one percentage point of margin would add 1,827.91 in profit. This is a scenario, not a forecast.

## Evidence and method

- [Sales data](../database.json) · Filter Division to Kapit, group by year, sum sales and profit, and count distinct order IDs. Margin equals total profit divided by total sales. The source does not specify currency.
- Local PDF evidence · *4 Combinations (year, division, category, segment)*, pages 11 and 15. Loss-making lines rose from 192 of 412 to 218 of 418. The report confirms the annual figures. The data alone cannot establish why individual products lost margin.
- Rose used WrenAI for calculations and RAGFlow for PDF retrieval. Local DeepSeek selected the audit recommendation from actions generated using the measured profit changes.

## Reproduce the comparison

From the repository root, run `python3 rose-intelligence/reproduce.py`. The script uses Python's built-in SQLite library with the public sales snapshot and [Rose's recommendation logic](advice.py). It prints the comparison and candidate actions. The interactive chatbot, model files, original documents and credentials stay on the local Mac.
