import boto3

s3 = boto3.client('s3')

def lambda_handler(event, context):

    buckets = s3.list_buckets()

    unencrypted_buckets = []

    for bucket in buckets['Buckets']:

        bucket_name = bucket['Name']

        try:
            s3.get_bucket_encryption(Bucket=bucket_name)
            print(f"{bucket_name} : Encryption Enabled")

        except Exception:
            print(f"{bucket_name} : Encryption NOT Enabled")
            unencrypted_buckets.append(bucket_name)

    print("Unencrypted Buckets:", unencrypted_buckets)

    return {
        'statusCode': 200,
        'body': str(unencrypted_buckets)
    }