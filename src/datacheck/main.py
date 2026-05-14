from io import StringIO
import csv

from .parsing import parse_args, load_device_vlans
from .models import Test


def demo_csv():
    print("Hello from datacheck!")
    data = StringIO("name,age\nAlice,30\nBob,25\n")
    reader = csv.DictReader(data)
    for row in reader:
        print(row)


def demo_vlans(csv_path: str) -> None:
    vlans = load_device_vlans(csv_path)
    for v in vlans:
        print(
            f"{v.main_gs_switch} VLAN {v.vlan_id}: "
            f"{v.master_router} {v.master_interface} {v.master_ip} "
            f"backup {v.backup_router} {v.backup_interface} {v.backup_ip} "
            f"DHCP={v.dhcp} RI={v.routing_instance}"
        )


def main() -> None:
    # Optional: collect Test objects or other helpers here
    demo_csv()
    args = parse_args()
    demo_vlans(args.csv_path)


if __name__ == "__main__":
    main()