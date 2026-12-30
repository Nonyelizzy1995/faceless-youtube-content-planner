from planner import add_row
import pytest
def test_add(tmp_path):
    p=tmp_path/"p.csv"; add_row(p,{"title":"T","hook":"H","script_status":"draft","voiceover_status":"todo","thumbnail_text":"T","upload_date":"2027-01-10"}); assert "title" in p.read_text()
def test_missing(tmp_path):
    with pytest.raises(ValueError): add_row(tmp_path/"p.csv",{"title":"T"})
