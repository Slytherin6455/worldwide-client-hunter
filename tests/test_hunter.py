from hunter import score, pitch
def test_title_match_scores():
    s,h,u=score("Freelance SEO Content Writer urgent","wordpress")
    assert s>=50 and "seo" in h and u
def test_body_only_rejected():
    assert score("Senior Systems Engineer","seo wordpress")[0]==0
def test_pitch_options_first():
    assert "Options first" in pitch("SEO help","Acme")
from advanced import enrich
def test_blocker_skips():
    l=enrich({"title":"SEO Writer US only","keywords":["seo"],"score":50},"native dutch required $50 per hour contact a@b.com")
    assert l["eligible_worldwide"] is False and l["contact_emails"]==["a@b.com"]
