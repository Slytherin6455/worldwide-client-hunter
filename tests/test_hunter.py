from hunter import score, pitch
def test_title_match_scores():
    s,h,u=score("Freelance SEO Content Writer urgent","wordpress")
    assert s>=50 and "seo" in h and u
def test_body_only_rejected():
    assert score("Senior Systems Engineer","seo wordpress")[0]==0
def test_pitch_options_first():
    assert "Options first" in pitch("SEO help","Acme")
