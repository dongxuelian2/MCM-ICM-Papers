"""Read across the five 2021 B budget requests. Amounts are in AUD."""
import csv
from pathlib import Path


def rows():
    # A blank denotes a question about scope. Never fill a missing printed cell with zero.
    yield "2102199", "23", "Plain total", 160000+970000, 1130000
    yield "2102199", "23", "Mountains minus normal (unallocated difference)", 830000-10000, None
    yield "2102199", "23", "Metropolis minus normal (unallocated difference)", 570000-10000, None
    yield "2104673", "23", "If every priced row is additional", 12*12000+10*1000+2*1000, None
    yield "2105363", "23", "Observation units", 200*10390, 2077200
    yield "2105363", "23", "Radio units", 32*10094.741, 323030
    yield "2105363", "23", "Sum of displayed extensions", 2077200+323030, 2401030
    yield "2105363", "23", "Sum using displayed unit prices", 200*10390+32*10094.741, 2401030
    yield "2116496", "25", "Equipment including maintenance", (80+104)*(10000+50), 1849200
    yield "2116496", "25", "Request explicitly approximate", 8*50000+1849200+250000, 2500000
    yield "2127300", "1,18,24", "Initial", (24+30)*10000, 540000
    yield "2127300", "1,18", "Radio increment", (27-24)*10000, 30000
    yield "2127300", "1,18", "Observation increment", (48-30)*10000, 18000
    yield "2127300", "1,18", "Overall increment", (48+27-24-30)*10000, 210000


if __name__ == "__main__":
    with Path(__file__).with_suffix(".csv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(("id", "pages", "line", "reconstructed", "printed", "computed_minus_printed"))
        for team, pages, item, estimate, printed in rows():
            gap = "" if printed is None else round(estimate-printed, 3)
            writer.writerow(("2021B-"+team, pages, item, round(estimate, 3), printed, gap))
