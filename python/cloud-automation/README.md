# ☁️ Cloud Automation – AWS EC2

This directory contains Python scripts that interact with AWS EC2 using **boto3**, focused on infrastructure visibility and basic security analysis.

---

## 🧠 Overview

These scripts demonstrate how to programmatically:

* Retrieve EC2 instances and their metadata
* Analyze Security Groups and detect potential security risks

They reflect real-world DevOps practices such as infrastructure inspection, troubleshooting, and security awareness.

---

## 📂 Scripts

### 🔹 `ec2_list_instances.py`

Lists EC2 instances and displays:

* Instance ID
* Instance Name (from tags)
* State (running, stopped)
* Instance type
* Public IP address

---

### 🔹 `ec2_security_group_audit.py`

Analyzes Security Groups and identifies potential risks:

* Lists inbound rules (ports and sources)
* Detects public exposure (`0.0.0.0/0`)
* Flags sensitive ports (SSH, RDP, databases)
* Identifies overly permissive rules

---

## ⚙️ Prerequisites

Before running the scripts, ensure you have:

* An AWS account
* A running EC2 instance (Linux)
* An IAM Role attached to the instance with EC2 permissions
* Python 3 installed
* boto3 installed

Install boto3:

```bash
pip install boto3
```

---

## 🔐 Authentication

This project uses **IAM Roles** for authentication.

No AWS access keys are required when running the scripts inside an EC2 instance.

---

## 🔌 Connect to EC2 (SSH)

To access your EC2 instance:

```bash
ssh -i your-key.pem ubuntu@your-ec2-public-dns
```

---

## ▶️ How to Use

### 1. Connect to your EC2 instance

```bash
ssh -i your-key.pem ubuntu@your-ec2-public-dns
```

---

### 2. Activate virtual environment (optional)

```bash
source .venv/bin/activate
```

---

### 3. Run the scripts

#### List EC2 instances

```bash
python ec2_list_instances.py
```

#### Audit Security Groups

```bash
python ec2_security_group.py
```

---

## 🌍 Configuration

Make sure the correct AWS region is set in the scripts:

```python
boto3.resource("ec2", region_name="us-east-2")
```

---

# 🔍 Use Cases & Real-World Scenarios

## 🔹 EC2 Instances – Use Cases

### 1. Infrastructure Inventory

In cloud environments, it is important to know:

* What instances are running
* Their state (running/stopped)
* Their IP addresses

👉 This script provides quick visibility into your infrastructure.

---

### 2. Troubleshooting

When systems fail, engineers need to verify:

* If an instance is running
* If it has a public IP
* If the correct instance type is being used

👉 This script helps diagnose operational issues quickly.

---

### 3. Resource Management

Helps identify:

* Unused or stopped instances
* Misconfigured resources

👉 Useful for cost optimization and governance.

---

## 🔹 Security Groups – Use Cases

### 1. Security Auditing

Security Groups act as virtual firewalls.

Example risks:

* `0.0.0.0/0` → open access from anywhere
* SSH (port 22) exposed publicly
* Databases exposed to the internet

👉 This script helps identify insecure configurations.

---

### 2. Troubleshooting Connectivity

Example issues:

* Cannot access a web server → port 80 closed
* Cannot connect via SSH → port 22 blocked

👉 Reviewing rules helps resolve connectivity problems.

---

### 3. Infrastructure Visibility

Helps understand:

* Existing security groups
* Applied rules
* Network exposure

---

### 4. Compliance & Best Practices

Supports:

* Least privilege principle
* Restricting access to trusted IP ranges

---

### 5. Automation Foundation

This script can be extended to:

* Generate security reports
* Trigger alerts
* Automatically remediate risks

---

## ⚠️ Risk Indicators Detected

* Public access (`0.0.0.0/0`)
* Sensitive ports exposed (SSH, RDP, databases)
* All ports open (0–65535)

These are common cloud security vulnerabilities.

---

## 🚀 Key Concepts Demonstrated

* AWS EC2 interaction with boto3
* IAM role-based authentication
* Infrastructure inspection
* Cloud security awareness
* Python automation for DevOps

---

## 📌 Future Improvements

* Export results to CSV/JSON
* Add logging and structured output
* Integrate alerts for critical risks
* Expand to other AWS services

---

## 👩‍💻 Author

Andrea Mora
DevOps Learner | Cloud | Automation

