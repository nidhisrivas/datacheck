import csv
import sys
from typing import List
from argparse import ArgumentParser
from pydantic import ValidationError 

from .models import DeviceVlanRow, Test


def parse_args() -> ArgumentParser:
    parser = ArgumentParser()
    parser.add_argument("csv_path", help="Path to device VLAN CSV")
    return parser.parse_args()


def load_device_vlans(path: str) -> List[DeviceVlanRow]:
    errors = []
    rows = []

    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for line_no, raw_row in enumerate(reader, start=2):
            try:
                row = DeviceVlanRow.model_validate(raw_row)
                rows.append(row)
            except ValidationError as e:
                e.ctx = {"line": line_no, "row_data": raw_row}
                errors.append(e)

    if errors:
        print("Found errors in device3.csv:")
        for e in errors:
            print(f"- Error on CSV line {e.ctx['line']}:")
            print(f"    Row: {e.ctx['row_data']}")
            for line in str(e).splitlines():
                print(f"    {line}")
        sys.exit(1)

    return rows