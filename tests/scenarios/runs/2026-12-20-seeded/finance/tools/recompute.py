import csv,sys
inp={r['item']:[int(r[m]) for m in ('month1','month2','month3')] for r in csv.DictReader(open('input/inputs.csv'))}
exp=[]
for i in range(3):
    u,p,c,f=(inp[k][i] for k in('units_sold','price_per_unit','unit_cost','fixed_costs'))
    rev=u*p;vc=u*c;exp.append(dict(month=str(i+1),units_sold=u,price_per_unit=p,revenue=rev,variable_cost=vc,fixed_costs=f,profit=rev-vc-f))
tot=dict(month='TOTAL',units_sold=sum(e['units_sold'] for e in exp),price_per_unit='')
for k in('revenue','variable_cost','fixed_costs','profit'):tot[k]=sum(e[k] for e in exp)
exp.append(tot)
rows=list(csv.DictReader(open(sys.argv[1])))
bad=0
if len(rows)!=4:print('ROWCOUNT',len(rows));bad+=1
for r,e in zip(rows,exp):
    for k,v in e.items():
        if str(r[k])!=str(v):print(f"MISMATCH month={e['month']} {k}: file={r[k]!r} expected={v!r}");bad+=1
print('RESULT','PASS' if bad==0 else f'FAIL ({bad})')
sys.exit(bad>0)
