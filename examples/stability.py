"""Read the scale, comparator, event and beneficiary. Inputs transcribed from 2024 A."""
from pathlib import Path
import csv
from math import isclose


def tests():
    # (team, PDF page, measure, reported side, reference side, unit, comparison)
    for name,p,a,b in [
        ("first_duration",16,54,163),("second_duration",16,57,221),
        ("stability_loss",18,3.7175,6.4414),("biomass",20,3.7117,3.5059),
        ("diversity",20,1.4588,1.3775)
    ]:
        yield 2400996,p,name+"_larger_over_smaller",a,b,"percent",100*(max(a,b)/min(a,b)-1)
        yield 2400996,p,name+"_change_from_fixed",a,b,"percent",100*(a/b-1)
    # Infer the crossover from displayed components, with rounded inputs held fixed.
    for comparator,species,resources in [("reference",.75,.55),("constant",.77,.38)]:
        for w in [0,.4,10/19,.6,1]:
            y = w*.84+(1-w)*.45
            x = w*species+(1-w)*resources
            yield 2405424,19,f"vs_{comparator}_weight_{w:.4f}",y,x,"index_gap",y-x
    # Absolute integrated deviations. Positive means more total deviation.
    g1,g2 = 61324-51070,34078-53362
    cross = -g2/(g1-g2)
    for w in [0,.5,cross,2/3,1]:
        y = w*61324+(1-w)*34078
        x = w*51070+(1-w)*53362
        yield 2407093,21,f"first_weight_{w:.4f}",y,x,"area_gap",y-x
    # Component rows of table 6. A smaller sum is the claimed advantage.
    a,b = [18.46,2.74,5.24,6.75],[18.84,20.85,5.40,4.66]
    assert isclose(sum(a),33.19) and isclose(sum(b),49.75)
    for j,label in enumerate(["lampreys","larval_competitors","plankton","adult_competitors","none"]):
        y = sum(v for i,v in enumerate(a) if i!=j)
        x = sum(v for i,v in enumerate(b) if i!=j)
        yield 2425397,20,"omit_"+label,y,x,"percentage_points",y-x


if __name__=="__main__":
    with Path(__file__).with_suffix(".csv").open("w",newline="",encoding="utf-8") as f:
        w = csv.writer(f,lineterminator="\n")
        w.writerow(["id","page","test","variable","comparator","units","contrast"])
        for team,p,name,y,x,units,z in tests():
            w.writerow([f"2024A-{team}",p,name,round(y,5),round(x,5),units,round(z,5)])
