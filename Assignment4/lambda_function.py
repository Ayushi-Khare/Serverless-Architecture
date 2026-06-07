import boto3

ec2 = boto3.client('ec2')

def lambda_handler(event, context):

    volumes = ec2.describe_volumes()

    snapshots = []

    for volume in volumes['Volumes']:

        snapshot = ec2.create_snapshot(
            VolumeId=volume['VolumeId'],
            Description='Assignment 4 Snapshot'
        )

        snapshots.append(snapshot['SnapshotId'])

    print("Snapshots Created:", snapshots)

    return {
        'statusCode': 200,
        'body': str(snapshots)
    }