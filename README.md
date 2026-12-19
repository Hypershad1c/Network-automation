# Open vSwitch Network Automation

A Python-based network automation project using Open vSwitch (OVS), designed to automate VLAN configuration, network auditing, and configuration backup and restoration.

## Project Overview

This project demonstrates how network administration tasks can be automated using Python and YAML with Open vSwitch.

## Technologies Used

- **Open vSwitch (OVS)** – Virtual network switching
- **Python 3** – Network automation
- **PyYAML** – YAML configuration management
- **Linux (Parrot OS)** – Automation environment
- **Network Namespaces & veth pairs** – Virtual network simulation

## Project Architecture

```text
network-automation-lab/
├── backups/
├── configs/
├── inventory/
│   └── vlans.yml
├── playbooks/
├── scripts/
│   ├── backup.py
│   ├── configure_vlan.py
│   ├── audit.py
│   └── restore.py
├── logs/
├── requirements.txt
└── README.md
```

## Features

### 1. VLAN Automation
Automatically configures VLAN IDs on Open vSwitch ports using a YAML inventory.

### 2. Network Audit
Checks bridge availability, bridge state, connected ports, and assigned VLAN IDs.

### 3. Configuration Backup
Creates timestamped YAML backups of the VLAN configuration.

### 4. Configuration Restore
Restores VLAN assignments from a YAML backup.

## Network Topology

```text
        PC1                         PC2
  192.168.10.10                192.168.10.20
       |                            |
       |                            |
    veth1                          veth2
    VLAN 10                        VLAN 20
       |                            |
       +---------- br0 -------------+
             Open vSwitch
```

## Installation

```bash
sudo apt update
sudo apt install -y openvswitch-switch python3 python3-venv

git clone https://github.com/YOUR_USERNAME/network-automation-lab.git
cd network-automation-lab

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
```

## Usage

Run the automation scripts from the project root:

```bash
python scripts/configure_vlan.py
python scripts/audit.py
python scripts/backup.py
python scripts/restore.py
```

The scripts use `sudo` when executing Open vSwitch commands.

## Author

Network Engineering & Cybersecurity

## Project Status

Core VLAN automation, auditing, backup, and restoration features implemented and tested in a virtual lab.
