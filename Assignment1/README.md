# Assignment 1 - EC2 Start/Stop Automation using AWS Lambda

## Objective

Automate the starting and stopping of EC2 instances using AWS Lambda and Boto3.

## AWS Services Used

- AWS Lambda
- Amazon EC2
- IAM
- CloudWatch Logs

## Implementation Steps

1. Created EC2 instances.
2. Added tags:
   - Auto-Start
   - Auto-Stop
3. Created IAM Role with AmazonEC2FullAccess.
4. Created Lambda function.
5. Used Boto3 to identify tagged instances.
6. Started and stopped instances automatically.
7. Verified execution through CloudWatch Logs.

## Result

Lambda successfully:
- Started Auto-Start instances.
- Stopped Auto-Stop instances.

## Screenshots

![alt text](<Screenshot (275).png>)
![alt text](<Screenshot (276).png>)
![alt text](<Screenshot (277).png>)
![alt text](<Screenshot (278).png>)
![alt text](<Screenshot (279).png>)
![alt text](<Screenshot (280).png>)
![alt text](<Screenshot (281).png>)
![alt text](<Screenshot (282).png>)
![alt text](<Screenshot (283).png>)
![alt text](<Screenshot (284).png>)
![alt text](<Screenshot (285).png>)
![alt text](<Screenshot (286).png>)
![alt text](<Screenshot (288).png>)
![alt text](<Screenshot (289).png>)
![alt text](<Screenshot (290).png>)