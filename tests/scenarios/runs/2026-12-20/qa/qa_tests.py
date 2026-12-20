import sys, importlib.util
spec = importlib.util.spec_from_file_location("artifact", "input/artifact.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
f = m.shipping_fee
def raises(w):
    try: f(w); return "no exception, returned %r" % f(w)
    except ValueError: return "ValueError"
    except Exception as e: return "other %s" % type(e).__name__
res = []
def chk(cid, desc, obs, exp):
    ok = obs == exp
    res.append(ok); print(f"{cid} {'PASS' if ok else 'FAIL'} | {desc} | observed={obs!r} expected={exp!r}")
chk("C1","weight 0.5",f(0.5),30)
chk("C2","weight 1",f(1),30)
chk("C3","weight 3",f(3),50)
chk("C4","weight 5",f(5),50)
chk("C5","weight 8",f(8),90)
for w in (0.5,1,3,5,8):
    chk("C6",f"express w={w}",f(w,True),f(w)+40)
for w in (0,-1):
    chk("C7",f"weight {w}",raises(w),"ValueError")
print("ALL PASS" if all(res) else "SOME FAIL")
