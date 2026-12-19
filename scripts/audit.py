
#!/usr/bin/env python3

import subprocess
import sys


BRIDGE = "br0"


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


def audit_network():
    print("=" * 45)
    print("       OPEN VSWITCH NETWORK AUDIT")
    print("=" * 45)

    # Check bridge
    bridges = run_command([
        "sudo", "ovs-vsctl", "list-br"
    ]).splitlines()

    if BRIDGE not in bridges:
        print(f"[ERROR] Bridge {BRIDGE} not found.")
        return

    print(f"[OK] Bridge {BRIDGE} exists.")

    # Check bridge state
    state = run_command([
        "ip", "link", "show", BRIDGE
    ])

    if "UP" in state:
        print(f"[OK] Bridge {BRIDGE} is UP.")
    else:
        print(f"[WARNING] Bridge {BRIDGE} is DOWN.")

    # Check ports and VLANs
    ports = run_command([
        "sudo", "ovs-vsctl", "list-ports", BRIDGE
    ]).splitlines()

    print("\nConnected ports:")

    for port in ports:
        vlan = run_command([
            "sudo", "ovs-vsctl", "get", "port",
            port, "tag"
        ])

        print(f"[OK] {port} -> VLAN {vlan}")

    print("\nAudit completed.")


if __name__ == "__main__":
    audit_network()
