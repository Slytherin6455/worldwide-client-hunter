#!/usr/bin/env python3
"""Worldwide client hunter: pull live buyer/job signals from public APIs,
score fast-hiring fit for SEO/content/WordPress/guest posts, output ready pitches.
Sources: Remotive, Arbeitnow, Hacker News Algolia. No keys, no scraping, no spam."""
import argparse, json, re, urllib.request, datetime
from advanced import enrich
KEYWORDS=["seo","content writer","wordpress","guest post","link building","copywriter","web developer","digital marketing","social media","shopify","ecommerce","local seo","google business","chatbot","website","blog writer","email marketing","ppc","google ads","video editor","graphic designer","virtual assistant","customer support","data entry","lead generation"]
def get(url):
    req=urllib.request.Request(url,headers={"User-Agent":"worldwide-client-hunter/1.0"})
    with urllib.request.urlopen(req,timeout=20) as r: return json.load(r)
EXCLUDE=["senior systems","engineer","procurement","gpu","nurse","driver","sales representative"]
def score(title,body=""):
    t,b=title.lower(),body.lower()
    if any(x in t for x in EXCLUDE): return 0,[],False
    hits=[k for k in KEYWORDS if k in t or k in b]
    title_hits=[k for k in KEYWORDS if k in t]
    if not title_hits: return 0,[],False
    urgent=any(w in t+" "+b for w in ["urgent","immediately","asap","hiring now","start today"])
    return len(title_hits)*30+len(hits)*5+(20 if urgent else 0),hits,urgent
def pitch(title,company):
    return (f"Hi {company or 'team'}, saw your need: {title}. Options first: SEO audit $25, content $20, "
            f"guest post $25-35 (any 5 for $100), website $200, chatbot $150, or any suitable task from $5+. "
            f"Share the priority task + target URL and I start today.")
def hunt(limit=20):
    out=[]
    try:
        for j in get("https://remotive.com/api/remote-jobs?limit=100").get("jobs",[]):
            s,h,u=score(j.get("title",""),re.sub("<[^>]+>"," ",j.get("description","")))
            if s: out.append({"source":"Remotive","title":j["title"],"company":j.get("company_name"),"country":j.get("candidate_required_location"),"url":j.get("url"),"score":s,"keywords":h,"urgent":u,"pitch":pitch(j["title"],j.get("company_name"))})
    except Exception as e: out.append({"source":"Remotive","error":str(e)})
    try:
        for j in get("https://www.arbeitnow.com/api/job-board-api").get("data",[]):
            s,h,u=score(j.get("title",""),re.sub("<[^>]+>"," ",j.get("description","")))
            if s: out.append({"source":"Arbeitnow","title":j["title"],"company":j.get("company_name"),"country":j.get("location"),"url":j.get("url"),"score":s,"keywords":h,"urgent":u,"pitch":pitch(j["title"],j.get("company_name"))})
    except Exception as e: out.append({"source":"Arbeitnow","error":str(e)})
    try:
        q=urllib.parse.quote("freelancer SEO OR WordPress OR content writer hiring")
        for hit in get(f"https://hn.algolia.com/api/v1/search_by_date?query={q}&tags=comment&hitsPerPage=30").get("hits",[]):
            text=re.sub("<[^>]+>"," ",hit.get("comment_text") or "")
            s,h,u=score(text[:120],text)
            if s: out.append({"source":"HackerNews","title":text[:120],"company":hit.get("author"),"country":"worldwide","url":f"https://news.ycombinator.com/item?id={hit.get('objectID')}","score":s,"keywords":h,"urgent":u,"pitch":pitch("your posted need",hit.get("author"))})
    except Exception as e: out.append({"source":"HackerNews","error":str(e)})
    try:
        for j in get("https://jobicy.com/api/v2/remote-jobs?count=50").get("jobs",[]):
            s,h,u=score(j.get("jobTitle",""),re.sub("<[^>]+>"," ",j.get("jobDescription","")))
            if s: out.append({"source":"Jobicy","title":j["jobTitle"],"company":j.get("companyName"),"country":j.get("jobGeo"),"url":j.get("url"),"score":s,"keywords":h,"urgent":u,"pitch":pitch(j["jobTitle"],j.get("companyName"))})
    except Exception as e: out.append({"source":"Jobicy","error":str(e)})
    try:
        for j in get("https://remoteok.com/api")[1:]:
            s,h,u=score(j.get("position",""),re.sub("<[^>]+>"," ",j.get("description","")))
            if s: out.append({"source":"RemoteOK","title":j["position"],"company":j.get("company"),"country":j.get("location"),"url":j.get("url"),"score":s,"keywords":h,"urgent":u,"pitch":pitch(j["position"],j.get("company"))})
    except Exception as e: out.append({"source":"RemoteOK","error":str(e)})
    good=[x for x in out if "score" in x]
    return {"generated":datetime.datetime.now(datetime.timezone.utc).isoformat(),"count":len(good),
            "leads":dedupe(sorted(good,key=lambda x:-x["score"]))[:limit],"errors":[x for x in out if "error" in x]}

# --- Unique layer: explainable score, dedupe, action plan ---
def explain(lead):
    reasons=[]
    if lead.get("urgent"): reasons.append("urgent wording")
    if lead.get("keywords"): reasons.append("service match: "+", ".join(lead["keywords"][:3]))
    if str(lead.get("country","")).lower() in ("worldwide","remote",""): reasons.append("worldwide/remote eligible")
    return reasons or ["title match"]
def dedupe(leads):
    seen=set(); out=[]
    for l in leads:
        key=(l.get("company","").lower(),l.get("title","").lower()[:60])
        if key in seen: continue
        seen.add(key); enrich(l,l.get("description","")); l["why"]=explain(l); l["next_action"]="pitch today" if l["score"]>=40 else "review then pitch"; out.append(l)
    return out

if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("--limit",type=int,default=20); a=ap.parse_args()
    print(json.dumps(hunt(a.limit),indent=2))
