from smarta2_hud.hud import render

def test_render_contains_header():
    out = render([("NOMINAL", "daily_focus", 65.0)])
    assert "Smarta2 Community HUD" in out
    assert "daily_focus" in out
