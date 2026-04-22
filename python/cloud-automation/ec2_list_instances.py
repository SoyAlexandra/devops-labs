import boto3

def get_instance_name(tags):
    if tags:
        for tag in tags:
            if tag["Key"] == "Name":
                return tag["Value"]
    return "Sin nombre"

def list_instances(ec2_resource):
    for instance in ec2_resource.instances.all():
        name = get_instance_name(instance.tags)

        print(f"ID: {instance.id}")
        print(f"Nombre: {name}")
        print(f"Estado: {instance.state['Name']}")
        print(f"Tipo: {instance.instance_type}")
        print(f"IP pública: {instance.public_ip_address}")
        print("-" * 40)

if __name__ == "__main__":
    ec2 = boto3.resource("ec2", region_name="us-east-2")
    list_instances(ec2)












