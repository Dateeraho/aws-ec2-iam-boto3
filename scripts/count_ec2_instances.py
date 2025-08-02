import boto3 
 
# Create EC2 client 
ec2 = boto3.client('ec2') 
 
# Describe instances 
response = ec2.describe_instances() 
 
# Counters 
running = 0 
stopped = 0 
terminated = 0 
 
# Loop through all instances 
for reservation in response['Reservations']: 
    for instance in reservation['Instances']: 
        state = instance['State']['Name'] 
        if state == 'running': 
            running += 1 
        elif state == 'stopped': 
            stopped += 1 
        elif state == 'terminated': 
            terminated += 1 
print(f"Running instances: {running}") 
print(f"Stopped instances: {stopped}") 
print(f"Terminated instances: {terminated}") 