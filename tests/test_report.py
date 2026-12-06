from generate_report import generate_report


def test_generate_report(sample_csv, tmp_path):
    target = tmp_path / "site"
    generate_report(sample_csv, target)
    html = (target / "index.html").read_text(encoding="utf-8")
    assert "OrderLab Report" in html
    assert "35,000 KRW" in html
