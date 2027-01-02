"""words.py <part>: every spoken word as word#n@time (use F.w("word", n)); speaker in brackets"""
import json,sys,collections
c=collections.Counter(); z=lambda q:"".join(x for x in q.lower() if x.isalnum()); L=None; o=""
for w in json.load(open(f"/home/user/long/eng/stories/{sys.argv[1]}/words.json")):
    k=z(w["w"]); c[k]+=1
    if w["line"]!=L: L=w["line"]; o+=f"\n[{dict(N='NARRATOR',H='HENRY',W='RIZZLY',P='PARR or PIGEON',D='DOG',S='GRAY SUIT',C='CROW',G='GRANDMA',M='SAM',R='RAY',F='FIREFIGHTER')[w['who']]}] "
    o+=f"{w['w']}"+(f"#{c[k]}" if c[k]>1 else "")+f"@{w['s']:.2f} "
print(o.strip())
