from smarta2_hud.monitor import check_state, summarise

def test_nominal():
    assert check_state("daily_focus", 65.0) == "NOMINAL"

def test_elevated():
    assert check_state("active_tasks", 80.0) == "ELEVATED"

def test_summarise():
    result = summarise({"a": 10.0})
    assert result[0][0] == "NOMINAL"
