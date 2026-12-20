import re
def comparison(q,options,query):
 q=q.lower()
 years=sorted(set(int(x) for x in re.findall(r'\b20\d\d\b',q)))
 divs=[v for v in options['division'] if re.search(r'\b'+re.escape(v.lower())+r'\b',q)]
 if len(divs)!=1 or not years or len(years)>2 or 'profit' not in q or not re.search('drop|declin|decreas|fell|fall|chang|increas|rose|grew|grow|compar|versus|year.over.year|yoy|lower|higher',q):return
 if re.search(r'\bq[1-4]\b',q) or any(k.lower() in q for k in options['subcategory']):return
 div=divs[0];end=years[-1];start=years[0] if len(years)==2 else end-1
 if not 2020<=start<end<=2023:return
 where=f" FROM orders WHERE division='{div}' AND sales_year IN ({start},{end})"
 totals=query('SELECT sales_year,sum(sales),sum(profit),count(distinct order_id)'+where+' GROUP BY sales_year ORDER BY sales_year')
 if len(totals)!=2:return
 (_,s,p,n),(_,t,r,m)=totals
 groups={}
 for yr,k,sales,profit,count in query('SELECT sales_year,subcategory,sum(sales),sum(profit),count(*)'+where+' GROUP BY sales_year,subcategory'):
  groups.setdefault(k,{} )[int(yr)]=(sales,profit,int(count))
 def pair(k):return [groups[k].get(y,(0,0,0)) for y in (start,end)]
 def delta(k):
  a,b=pair(k);return b[1]-a[1]
 ranked=sorted(groups,key=delta,reverse=r>p)
 def margin(x):return f'{x[1]/x[0]:.2%}' if x[0] else 'no sales'
 change=f'{(r-p)/abs(p):+.1%}' if p else 'zero base'
 text=[f'{div} · {start} → {end}',f'Sales {s:,.2f} → {t:,.2f} ({(t-s)/s:+.1%}). Orders {int(n)} → {int(m)}.',f'Profit {p:,.2f} → {r:,.2f} ({r-p:+,.2f}, {change}). Margin {p/s:.2%} → {r/t:.2%}.']
 if t>s and r<p:text.append('Sales grew, but the lower margin more than offset that growth.')
 for k in ranked[:2]+ranked[-1:]:
  a,b=pair(k);text.append(f'{k} profit {a[1]:,.2f} → {b[1]:,.2f} ({delta(k):+,.2f}). Margin {margin(a)} → {margin(b)}.')
 k=ranked[0];a,b=pair(k);other=ranked[1];c,d=pair(other)
 if r<p:
  lead=f'{div} · Review {k} first. Profit fell {abs(delta(k)):,.2f} across the two years, with margin moving from {margin(a)} to {margin(b)}.'
  choices=[f'{lead} Audit the {b[2]} lines from {end} by product, selling price and cost before changing discounts. '+(f'At {end} sales, each percentage point of margin recovered adds {b[0]/100:,.2f} in profit.' if b[0] else 'Check which prior orders did not recur.'),
  f'{lead} Compare the {a[2]} earlier lines with the {b[2]} later ones by model. Flag repeat losses for price review. Also review the {d[2]} {other} lines from {end} that together generated {d[1]:,.2f} profit.']
 else:
  choices=[f'{div} · Check whether the {delta(k):,.2f} gain in {k} came from repeat sales before raising inventory.',f'{div} · Compare the {b[2]} {k} lines in {end} with {a[2]} in {start} to see whether the {delta(k):,.2f} gain is repeatable.']
 return '\n'.join(text),choices

def actions(q,result):
 if 'shipping per Tables line' in result:
  costs=result.split('Average shipping per Tables line was ')[1].split(' (')[0]
  return [f'Tables shipping averaged {costs}. Request competing quotes for the same routes and sizes before switching carriers.',f'Compare delivery quotes for Tables by size and route. Use the observed shipping gap ({costs}) to prioritize expensive routes.']
 if ' · ' in result and 'distinct orders' not in result:
  name,value=result.split(' · ',1)
  return [f'Compare {name}’s product margins with the runner-up before copying its sales strategy. Use {value} as the benchmark.',f'Break down {name}’s {value} by product group and check which products generated repeat orders before expanding them.']
 if 'distinct orders' in result:
  count=result.split(' · ')[0]
  return [f'Compare the {count} with the equivalent prior period, separating repeat customers from new ones.',f'Group the {count} by product and review profit per order before increasing sales targets.']
 return []
