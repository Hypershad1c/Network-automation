
#!/usr/bin/env python3

import subprocess
import yaml
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
BACKUP_FILE = PROJECT_DIR / "backups" / "ovs_config.yml"


def run_command(command):
    subprocess.run(command, check=True)


def restore_configuration():
    if not BACKUP_FILE.exists():
        print("[ERROR] Backup file not found.")
        sys.exit(1)

    with open(BACKUP_FILE, "r") as file:
        config = yaml.safe_load(file)

    for item in config["vlans"]:
        port = item["port"]
        vlan_id = item["vlan_id"]

        if not isinstance(vlan_id, int) or not 1 <= vlan_id <= 4094:
            print(f"[ERROR] Invalid VLAN ID: {vlan_id}")
            sys.exit(1)

        run_command([
            "sudo", "ovs-vsctl", "set", "port",
            port, f"tag={vlan_id}"
        ])

        print(f"[SUCCESS] Restored {port} -> VLAN {vlan_id}")


if __name__ == "__main__":
    try:
        restore_configuration()
    except (subprocess.CalledProcessError, KeyError, yaml.YAMLError) as error:
        print(f"[ERROR] {error}")
        sys.exit(1)
