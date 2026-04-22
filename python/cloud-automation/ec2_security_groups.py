import boto3

# Common sensitive ports that should not be publicly exposed
SENSITIVE_PORTS = {
    22: "SSH",
    3389: "RDP",
    3306: "MySQL",
    5432: "PostgreSQL",
    27017: "MongoDB"
}

def analyze_security_groups(ec2_resource):
    for sg in ec2_resource.security_groups.all():
        print("\n" + "=" * 50)
        print(f"🔐 Security Group: {sg.group_name}")
        print(f"ID: {sg.id}")
        print("=" * 50)

        # Check if there are inbound rules
        if not sg.ip_permissions:
            print("No inbound rules defined.")
            continue

        for rule in sg.ip_permissions:
            from_port = rule.get('FromPort')
            to_port = rule.get('ToPort')
            ip_ranges = rule.get('IpRanges', [])

            for ip in ip_ranges:
                cidr = ip.get('CidrIp')

                print(f"\nPort range: {from_port}-{to_port}")
                print(f"Source: {cidr}")

                # Basic classification: public vs private access
                if cidr == "0.0.0.0/0":
                    print("⚠️ Public access (open to the world)")
                else:
                    print("🔒 Restricted access")

                # Detect high-risk exposure of sensitive services
                if cidr == "0.0.0.0/0" and from_port in SENSITIVE_PORTS:
                    print(f"🚨 CRITICAL RISK: {SENSITIVE_PORTS[from_port]} exposed to the internet")

                # Detect overly permissive rule (all ports open)
                if from_port == 0 and to_port == 65535:
                    print("🚨 CRITICAL RISK: All ports are open")

def main():
    # Initialize EC2 resource in the correct region
    ec2 = boto3.resource("ec2", region_name="us-east-2")
    analyze_security_groups(ec2)

if __name__ == "__main__":
    main()
