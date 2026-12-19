#!/usr/bin/env python3

import subprocess
import yaml
import sys


CONFIG_FILE = "inventory/vlans.yml"


def run_command(command):
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout.strip()

    except subprocess.CalledProcessError as error:
        print(f"[ERROR] {error.stderr.strip()}")
        sys.exit(1)


def configure_vlan(port, vlan_id):
    if not isinstance(vlan_id, int) or not 1 <= vlan_id <= 4094:
        raise ValueError(f"Invalid VLAN ID: {vlan_id}")

    print(f"[INFO] Configuring {port} on VLAN {vlan_id}")

    run_command([
        "sudo", "ovs-vsctl", "set", "port",
        port, f"tag={vlan_id}"
    ])

    print(f"[SUCCESS] {port} -> VLAN {vlan_id}")


def main():
    try:
        with open(CONFIG_FILE, "r") as file:
            config = yaml.safe_load(file)

        for vlan in config["vlans"]:
            configure_vlan(
                vlan["port"],
                vlan["vlan_id"]
            )

        print("\n[INFO] VLAN configuration completed.")

    except (FileNotFoundError, KeyError, yaml.YAMLError, ValueError) as error:
        print(f"[ERROR] {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()
