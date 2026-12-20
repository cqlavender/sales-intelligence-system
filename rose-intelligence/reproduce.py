"""Reproduce the Kapit comparison with Python 3 and the repository's public sales snapshot."""
import json
import sqlite3
from pathlib import Path
from advice import comparison

rows = json.loads((Path(__file__).resolve().parents[1] / 'database.json').read_text(encoding='utf-8'))['rows']
db = sqlite3.connect(':memory:')
db.execute('CREATE TABLE orders(order_id, sales_year, division, subcategory, sales, profit)')
db.executemany('INSERT INTO orders VALUES (?,?,?,?,?,?)',
               ((r[0], int(r[1]), r[3], r[7], r[8], r[9]) for r in rows))
options = {'division': {r[3] for r in rows}, 'subcategory': {r[7] for r in rows}}
question = 'Why did Kapit’s profit drop by 11.9% in 2023?'
summary, choices = comparison(question, options, lambda sql: db.execute(sql).fetchall())
print(summary)
print('\nCandidate actions for the local model')
print(*choices, sep='\n')
