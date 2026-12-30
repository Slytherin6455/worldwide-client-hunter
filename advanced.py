"""Advanced lead intelligence: eligibility, salary, contact, risk, follow-up."""
import re, datetime
BLOCKERS=["us only","usa only","must be based in","native dutch","native german","eu citizen","work authorization required","security clearance"]
def enrich(lead,description=""):
    text=(lead.get("title","")+" "+description).lower()
    lead["eligible_worldwide"]=not any(b in text for b in BLOCKERS)
    lead["risk_flags"]=[b for b in BLOCKERS if b in text]
    m=re.search(r"(\$|€|£)\s?([\d,]+(?:\.\d+)?)\s*(k)?\s*(?:-|–|to)?\s*(\$|€|£)?\s*([\d,]+)?\s*(per hour|/hr|per month|/month|per year|/year)?",description,re.I)
    lead["salary_hint"]=m.group(0).strip() if m else None
    lead["contact_emails"]=sorted(set(re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",description)))[:3]
    today=datetime.date.today()
    lead["follow_up_dates"]=[str(today+datetime.timedelta(days=d)) for d in (3,7,14)]
    service=(lead.get("keywords") or ["seo"])[0]
    lead["pitch_variant"]={"service":service,"hook":f"Your {service} need matches my exact service list","cta":"Reply with target URL and I send options today"}
    if not lead["eligible_worldwide"]: lead["next_action"]="skip - eligibility blocker"
    return lead
