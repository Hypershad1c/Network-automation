
#!/usr/bin/env python3

import yaml
from datetime import datetime
from pathlib import Path
import sys

PROJECT_DIR = Path(__file__).resolve().parent.parent
CONFIG_FILE = PROJECT_DIR / "inventory" / "vlans.yml"
BACKUP_DIR = PROJECT_DIR / "backups"


def backup_configuration():
    try:
        with open(CONFIG_FILE, "r") as file:
            config = yaml.safe_load(file)

        if not isinstance(config, dict) or "vlans" not in config:
            raise ValueError("Invalid VLAN configuration.")

        BACKUP_DIR.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_file = BACKUP_DIR / f"ovs_config_{timestamp}.yml"
        latest_file = BACKUP_DIR / "ovs_config.yml"

        backup_data = yaml.safe_dump(
            config,
            sort_keys=False
        )

        backup_file.write_text(backup_data)
        latest_file.write_text(backup_data)

        print("[SUCCESS] YAML configuration backed up.")
        print(f"[INFO] Backup: {backup_file}")

    except (OSError, yaml.YAMLError, ValueError) as error:
        print(f"[ERROR] {error}")
        sys.exit(1)


if __name__ == "__main__":
    backup_configuration()
