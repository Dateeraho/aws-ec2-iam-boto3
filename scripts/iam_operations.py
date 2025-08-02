import boto3 
 
# Create IAM client 
iam = boto3.client('iam') 
 
# List IAM Users 
def list_users(): 
    response = iam.list_users() 
    print("IAM Users:") 
    for user in response['Users']: 
        print(user['UserName']) 
 
# Create IAM User 
def create_user(user_name): 
    iam.create_user(UserName=user_name) 
    print(f"User {user_name} created.") 
 
# Delete IAM User 
def delete_user(user_name): 
    iam.delete_user(UserName=user_name) 
    print(f"User {user_name} deleted.") 
 
# Attach Policy to User 
def attach_policy(user_name, policy_arn): 
    iam.attach_user_policy( 
        UserName=user_name, 
        PolicyArn=policy_arn 
    ) 
    print(f"Policy {policy_arn} attached to {user_name}.") 
 
# Main function 
if __name__ == "__main__": 
    list_users() 
    create_user('testuser123') 
    attach_policy('testuser123', 'arn:aws:iam::aws:policy/AmazonEC2ReadOnlyAccess') 
    delete_user('testuser123')