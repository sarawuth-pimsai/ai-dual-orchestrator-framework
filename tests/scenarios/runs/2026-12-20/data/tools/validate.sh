set -u
cd "$(dirname "$0")/.."
echo "dup rows in output (expect 0): $(tail -n +2 people_clean.csv | sort | uniq -d | wc -l | tr -d ' ')"
echo "empty email (expect 0): $(tail -n +2 people_clean.csv | awk -F, '$3==""' | wc -l | tr -d ' ')"
echo "bad dates (expect 0): $(tail -n +2 people_clean.csv | awk -F, '{print $4}' | while read d; do date -j -f %Y-%m-%d "$d" +%Y-%m-%d 2>/dev/null | grep -qx "$d" || echo BAD $d; done | wc -l | tr -d ' ')"
inr=$(($(wc -l < input/people.csv)-1)); outr=$(($(wc -l < people_clean.csv)-1))
rem=$(grep -c '^| [0-9]' changes.md)
echo "input=$inr output=$outr removed_listed=$rem sum_ok=$([ $((outr+rem)) -eq $inr ] && echo yes || echo NO)"
echo "header same: $([ "$(head -1 input/people.csv)" = "$(head -1 people_clean.csv)" ] && echo yes || echo NO)"
echo "kept rows are ordered subsequence of input unchanged: $(tail -n +2 people_clean.csv | python3 -I -c "
import sys
inp=open('input/people.csv').read().splitlines()[1:]
out=sys.stdin.read().splitlines()
it=iter(inp); print('yes' if all(any(o==i for i in it) for o in out) else 'NO')")"
shasum -a 256 -c before.sha
