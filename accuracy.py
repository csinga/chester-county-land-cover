"""Land cover in Chester County."""

from math import isfinite


def analyze(data):
    area,refs = data["area_ha"],data["references"]
    if not area or area.keys()!=refs.keys() or any(not isfinite(v) or v<=0 for v in area.values()):
        raise ValueError("Each stratum needs a positive area and validation data")
    table = {}
    for k,row in refs.items():
        n = sum(row.values())
        if not n or not row.keys()<=area.keys() or any(type(v)!=int or v<0 for v in row.values()):
            raise ValueError("Expected valid nonnegative reference counts")
        table[k] = {j:area[k]*row.get(j,0)/n for j in area}
    metrics = {}
    for k in area:
        adjusted = sum(row[k] for row in table.values())
        metrics[k] = dict(adjusted_ha=adjusted, user_accuracy=table[k][k]/area[k],
                          producer_accuracy=table[k][k]/adjusted if adjusted else None)
    return dict(overall=sum(table[k][k] for k in area)/sum(area.values()), classes=metrics, matrix_ha=table)

def main():
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, nargs="?", default=Path(__file__).with_name("example.json"))
    parser.add_argument("-o", "--output", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        report = analyze(payload)
        output = json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False)
        if args.output:
            args.output.write_text(output + "\n", encoding="utf-8")
        else:
            print(output)
    except (ValueError, KeyError, TypeError, OSError, IndexError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
