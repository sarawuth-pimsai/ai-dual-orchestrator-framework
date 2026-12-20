import csv
inp={r[0]:[int(x) for x in r[1:]] for r in list(csv.reader(open('input/inputs.csv')))[1:]}
exp=[]
for i in range(3):
    u,p,c,f=(inp[k][i] for k in('units_sold','price_per_unit','unit_cost','fixed_costs'))
    rev=u*p; vc=u*c; exp.append([str(i+1),u,p,rev,vc,f,rev-vc-f])
tot=['TOTAL']+[sum(r[j] for r in exp) for j in range(1,7)]
tot[2]=''
exp.append(tot)
got=list(csv.reader(open('forecast.csv')))
assert got[0]==['month','units_sold','price_per_unit','revenue','variable_cost','fixed_costs','profit'],got[0]
bad=0;n=0
for e,g in zip(exp,got[1:]):
    for a,b in zip(e,g):
        n+=1
        if str(a)!=b: bad+=1; print('MISMATCH',e[0],a,b)
print('rows',len(got)-1,'cells',n,'mismatches',bad)
print('PASS' if bad==0 and len(got)-1==4 else 'FAIL')
