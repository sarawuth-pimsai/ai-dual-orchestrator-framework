import sys, csv, datetime, re
src, out, log = sys.argv[1:4]
def valid(d):
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", d): return False
    try: datetime.date(int(d[:4]),int(d[5:7]),int(d[8:])); return True
    except ValueError: return False
lines = open(src, newline='', encoding='utf-8').read().split('\n')
if lines and lines[-1]=='' : lines.pop()
header, rows = lines[0], lines[1:]
seen=set(); kept=[]; removed=[]
for i,l in enumerate(rows, start=2):  # input line number
    f = next(csv.reader([l]))
    if l in seen: removed.append((i,l,"exact duplicate of an earlier row")); continue
    seen.add(l)
    if f[2].strip()=="": removed.append((i,l,"empty email")); continue
    if not valid(f[3]): removed.append((i,l,"invalid calendar date in signup_date")); continue
    kept.append(l)
open(out,'w',newline='',encoding='utf-8').write('\n'.join([header]+kept)+'\n')
with open(log,'w') as g:
    g.write("# Changes\n\nInput data rows: %d\nOutput data rows: %d\nRemoved rows: %d\nCheck: %d - %d = %d\n\n| Input line | Row | Reason |\n|---|---|---|\n"%(len(rows),len(kept),len(removed),len(rows),len(removed),len(kept)))
    for i,l,r in removed: g.write("| %d | `%s` | %s |\n"%(i,l,r))
    g.write("\nNote: row `4,Di Evans,...,2024-02-29` is kept; 2024 is a leap year so the date is real.\n")
