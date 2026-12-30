"""Outreach sequences like outbound sales tools: 3-touch, options-first, no spam."""
def sequence(lead):
    name=lead.get("company") or "team"; title=lead.get("title","your need")
    return [
      {"day":0,"channel":"email/dm","subject":f"{title} - options","body":lead.get("pitch","")},
      {"day":3,"channel":"follow-up","subject":"Quick follow-up","body":f"Hi {name}, following up on {title}. I can send matching options with price today, pay after live. Target URL?"},
      {"day":7,"channel":"breakup","subject":"Should I close this?","body":f"Hi {name}, should I close this or send the options list? One reply is enough."},
    ]
