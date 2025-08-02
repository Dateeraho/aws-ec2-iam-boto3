import boto3 
 
# Create EC2 client 
ec2 = boto3.client('ec2') 
 
# Get stopped instances 
response = ec2.describe_instances( 
    Filters=[{'Name': 'instance-state-name', 'Values': ['stopped']}] 
) 
 
stopped_instances = [] 
 
for reservation in response['Reservations']: 
    for instance in reservation['Instances']: 
        stopped_instances.append(instance['InstanceId']) 
 
# Start instances 
if stopped_instances: 
    ec2.start_instances(InstanceIds=stopped_instances) 
    print(f"Starting instances: {stopped_instances}") 
else: 
    print("No stopped instances found.")