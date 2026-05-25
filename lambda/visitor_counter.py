import json
import boto3

# Initialize DynamoDB client
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('cloud-resume-visitor-count')

def lambda_handler(event, context):
    """
    This function:
    1. Reads the current visitor count from DynamoDB
    2. Increments it by 1
    3. Saves the new count back to DynamoDB
    4. Returns the new count
    """
    
    try:
        # Get the current count
        response = table.get_item(Key={'id': 'visitor_count'})
        current_count = int(response['Item']['views'])
        
        # Increment by 1
        new_count = current_count + 1
        
        # Save the new count back to DynamoDB
        table.put_item(Item={'id': 'visitor_count', 'views': str(new_count)})
        
        # Return the new count
        return {
            'statusCode': 200,
            'headers': {
                'Access-Control-Allow-Origin': '*',
                'Access-Control-Allow-Methods': 'GET',
                'Access-Control-Allow-Headers': 'Content-Type'
            },
            'body': json.dumps({'count': new_count})
        }
    
    except Exception as e:
        return {
            'statusCode': 500,
            'headers': {
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps({'error': str(e)})
        }