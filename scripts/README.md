# AWS EC2 and IAM Automation using Python & Boto3

This project contains a set of Python scripts that automate basic AWS infrastructure operations using the Boto3 SDK. It includes managing EC2 instance states and performing IAM user operations programmatically.

---

## 📌 Objective

The goal of this project is to get hands-on experience with automating AWS services like EC2 and IAM using Python. The scripts are designed to demonstrate real-world tasks such as:
- Counting EC2 instance states
- Starting and stopping EC2 instances
- Managing IAM users

---

## 🧰 Tools & Technologies

- **Python 3.7+**
- **Boto3** (AWS SDK for Python)
- **AWS CLI** (for credentials configuration)
- **Amazon EC2 & IAM**

---

## 🧾 Scripts Overview

| Script                          | Description                                                                 |
|---------------------------------|-----------------------------------------------------------------------------|
| `count_ec2_instances.py`        | Counts running, stopped, and terminated EC2 instances in the current region |
| `start_stopped_instances.py`    | Starts all EC2 instances that are currently stopped                         |
| `stop_running_instances.py`     | Stops all currently running EC2 instances                                   |
| `iam_operations.py`             | Lists IAM users, creates a new user, attaches a policy, and deletes a user  |

Each script is modular and can be run independently based on the desired AWS operation.

---

## 📁 Folder Structure

aws-ec2-iam-boto3/
├── scripts/
│ ├── count_ec2_instances.py
│ ├── start_stopped_instances.py
│ ├── stop_running_instances.py
│ └── iam_operations.py
├── requirements.txt
├── .gitignore
└── README.md


## ⚙️ Setup Instructions

### 1. Clone the Repository

git clone https://github.com/Dateeraho/aws-ec2-iam-boto3.git
cd aws-ec2-iam-boto3

2. Configure AWS Credentials
Ensure your AWS credentials are set up using:
aws configure

You must provide your:

AWS Access Key ID

AWS Secret Access Key

Default Region (e.g., ap-south-1)

3. Install Dependencies
pip install -r requirements.txt

## Run the Scripts
cd scripts

# Count EC2 instances
python count_ec2_instances.py

# Start stopped EC2 instances
python start_stopped_instances.py

# Stop running EC2 instances
python stop_running_instances.py

# Perform IAM operations
python iam_operations.py
🛑 Notes & Considerations
IAM script will try to create and delete a user — ensure you have proper permissions.

EC2 instance changes (start/stop) may take a few seconds to reflect.

Always clean up unused resources to avoid AWS billing.

Modify the user/policy names in the IAM script as needed to prevent naming conflicts.

📚 Learning Outcomes
Working knowledge of Boto3 and AWS resource management

Hands-on experience with EC2 lifecycle operations

Understanding of IAM user management via automation

Exposure to Python scripting in real cloud environments