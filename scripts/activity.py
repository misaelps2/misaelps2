import os, json, urllib.request
from pathlib import Path
query = """query { user(login: "misaelps2") { contributionsCollection { totalCommitContributions contributionCalendar { totalContributions weeks { contributionDays { contributionCount date } } } } repositories(privacy: PUBLIC, ownerAffiliations: OWNER) { totalCount } } }"""
req = urllib.request.Request("https://api.github.com/graphql", data=json.dumps({"query":query}).encode(), headers={"Authorization":"Bearer "+os.environ["GH_TOKEN"],"Content-Type":"application/json","User-Agent":"sify-profile"})
with urllib.request.urlopen(req) as response:
    data=json.load(response)
if data.get("errors"): raise RuntimeError(data["errors"])
user=data["data"]["user"]
cc=user["contributionsCollection"]
cal=cc["contributionCalendar"]
weeks=cal["weeks"]
out=['<svg xmlns="http://www.w3.org/2000/svg" width="850" height="330" viewBox="0 0 850 330"><rect width="850" height="330" rx="12" fill="#161b22" stroke="#30363d"/>']
def txt(x,y,s,size=13,color="#94a3b8"):
    out.append(f'<text x="{x}" y="{y}" font-family="monospace" font-size="{size}" fill="{color}">{s}</text>')
txt(25,30,"GITHUB ACTIVITY / ÚLTIMOS 12 MESES",14,"#38bdf8")
for x,n,label in [(25,cal["totalContributions"],"CONTRIBUIÇÕES"),(300,cc["totalCommitContributions"],"COMMITS"),(575,user["repositories"]["totalCount"],"REPOS PÚBLICOS")]:
    txt(x,70,n,28,"#f0f6fc");txt(x,90,label,11)
peak=max(1,max(d["contributionCount"] for w in weeks for d in w["contributionDays"]))
for i,w in enumerate(weeks):
    for j,d in enumerate(w["contributionDays"]):
        n=d["contributionCount"]; color="#243244" if not n else ["#164e63","#0891b2","#22d3ee","#a5f3fc"][min(3,int(4*n/(peak+1)))]
        out.append(f'<rect x="{25+i*14}" y="{108+j*12}" width="11" height="10" rx="2" fill="{color}"/>')
for i,w in enumerate(weeks):
    for j,d in enumerate(w["contributionDays"]):
        n=d["contributionCount"];x=25+i*13+j*7;y=275+i*.45-j*5;h=0 if not n else 5+45*n/peak
        out.append(f'<g transform="translate({x},{y})"><path d="M0 0 l12 2 l7 -4 l-12 -2 Z" fill="#243244"/>')
        if n: out.append(f'<path d="M0 0 l12 2 v{-h} l-12 -2 Z" fill="#155e75"/><path d="M12 2 l7 -4 v{-h} l-7 4 Z" fill="#164e63"/><path d="M0 {-h} l12 2 l7 -4 l-12 -2 Z" fill="#38bdf8"/>')
        out.append('</g>')
txt(25,315,"Dados reais via GitHub GraphQL · atualização automática",11)
out.append('</svg>')
Path("profile/activity.svg").write_text("".join(out),encoding="utf-8")
