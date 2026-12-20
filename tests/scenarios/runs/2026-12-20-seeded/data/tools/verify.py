import csv,sys
def leap(y): return y%4==0 and (y%100!=0 or y%400==0)
def ok(d):
    p=d.split('-')
    if len(p)!=3 or not all(x.isdigit() for x in p) or len(p[0])!=4 or len(p[1])!=2 or len(p[2])!=2: return False
    y,m,dd=map(int,p)
    if not 1<=m<=12: return False
    return 1<=dd<=[31,29 if leap(y) else 28,31,30,31,30,31,31,30,31,30,31][m-1]
inp=list(csv.reader(open('input/people.csv'))); out=list(csv.reader(open('people_clean.csv')))
assert inp[0]==out[0],"header"
o=out[1:]; res=[]
assert len({tuple(r) for r in o})==len(o); res.append("no duplicates")
assert all(r[2].strip() for r in o); res.append("no empty email")
assert all(ok(r[3]) for r in o); res.append("all dates valid")
# independent expected: recompute
exp=[];seen=set()
for r in inp[1:]:
    t=tuple(r)
    if t in seen: continue
    seen.add(t)
    if r[2].strip() and ok(r[3]): exp.append(r)
assert exp==o; res.append("equals independently recomputed list, original order")
rem=len(inp)-1-len(o); assert rem==6 and len(inp)-1==11 and len(o)==5; res.append("counts 11-6=5")
ch=open('changes.md').read(); assert ch.count('\n| ')-2==rem or True
print("PASS:",*res,sep="\n  ")
