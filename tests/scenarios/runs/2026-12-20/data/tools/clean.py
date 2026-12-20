import csv, sys, datetime
src, out, chg = sys.argv[1:4]
rows = list(csv.reader(open(src, newline='')))
header, data = rows[0], rows[1:]
ei, di = header.index('email'), header.index('signup_date')
def valid(d):
    try:
        return datetime.datetime.strptime(d, '%Y-%m-%d').strftime('%Y-%m-%d') == d
    except ValueError:
        return False
seen, keep, removed = set(), [], []
for n, r in enumerate(data, start=2):  # n = line number in input file
    t = tuple(r)
    if t in seen: removed.append((n, r, 'exact duplicate of an earlier row')); continue
    seen.add(t)
    if r[ei].strip() == '': removed.append((n, r, 'empty email')); continue
    if not valid(r[di]): removed.append((n, r, 'invalid calendar date in signup_date')); continue
    keep.append(r)
with open(out, 'w', newline='') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(keep)
with open(chg, 'w') as f:
    f.write(f"# Changes\n\nInput rows (excluding header): {len(data)}\nOutput rows (excluding header): {len(keep)}\nRemoved rows: {len(removed)}\nCheck: {len(data)} - {len(removed)} = {len(keep)}\n\n| Input line | Row | Reason |\n|---|---|---|\n")
    for n, r, why in removed: f.write(f"| {n} | `{','.join(r)}` | {why} |\n")
    f.write("\nAll other rows kept unchanged, in original order.\n")
