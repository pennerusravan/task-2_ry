import json
import boto3

def lambda_handler(event, context):
    ec2 = boto3.client('ec2')

    response = ec2.describe_instances()

    return {
        'statusCode': 200,
        'body': json.dumps("EC2 is reachable and Lambda is working")
    }