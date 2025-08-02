import boto3 
 
# Create EC2 client 
ec2 = boto3.client('ec2') 
 
# Get running instances 
response = ec2.describe_instances( 
    Filters=[{'Name': 'instance-state-name', 'Values': ['running']}] 
) 
 
running_instances = [] 
 
for reservation in response['Reservations']: 
    for instance in reservation['Instances']: 
        running_instances.append(instance['InstanceId']) 
 
# Stop instances 
if running_instances: 
    ec2.stop_instances(InstanceIds=running_instances) 
    print(f"Stopping instances: {running_instances}") 
else: 
    print("No running instances found.")