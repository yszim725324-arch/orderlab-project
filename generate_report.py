from pathlib import Path

from orderlab.csv_report import revenue_from_csv


def generate_report(source="data/sample_orders.csv", output="site"):
    revenue = revenue_from_csv(source)
    site = Path(output)
    site.mkdir(exist_ok=True, parents=True)
    (site / "index.html").write_text(
        '<!doctype html><html lang="en"><meta charset="utf-8">'
        "<title>OrderLab Report</title><h1>OrderLab Report</h1>"
        f"<p>Revenue: {revenue:,} KRW</p></html>",
        encoding="utf-8",
    )


if __name__ == "__main__":
    generate_report()
