import boto3

comprehend = boto3.client('comprehend')

def lambda_handler(event, context):

    text = "I love AWS and serverless computing."

    response = comprehend.detect_sentiment(
        Text=text,
        LanguageCode='en'
    )

    print("Sentiment:", response['Sentiment'])

    return {
        'statusCode': 200,
        'sentiment': response['Sentiment']
    }