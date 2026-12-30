"""Render leads to a standalone HTML dashboard."""
import html, json, sys
def render(data):
    rows="".join(f"<tr><td>{l['score']}</td><td>{html.escape(l['title'])}</td><td>{html.escape(str(l.get('company')))}</td><td>{html.escape(str(l.get('country')))}</td><td>{html.escape(l.get('next_action',''))}</td><td><a href='{html.escape(l.get('url',''))}'>open</a></td></tr>" for l in data["leads"])
    return f"<!doctype html><title>Client Hunter</title><h1>Worldwide Client Hunter</h1><p>{data['count']} leads</p><table border=1><tr><th>Score<th>Title<th>Company<th>Country<th>Next<th>Link{rows}</table>"
if __name__=="__main__":
    data=json.load(open(sys.argv[1])); open(sys.argv[2],"w").write(render(data)); print(sys.argv[2])
