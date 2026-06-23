import json
import boto3

# Connect to SageMaker
sagemaker_runtime = boto3.client('sagemaker-runtime')

def lambda_handler(event, context):
    """
    API Gateway sends customer data here
    We send it to SageMaker and return prediction
    """
    
    try:
        # Step 1: Get customer data from API request
        print("Received request:", event)
        
        # Parse the body
        if 'body' in event:
            body = json.loads(event['body'])
        else:
            body = event
        
        print("Customer data:", body)
        
        # Step 2: Call SageMaker endpoint
        response = sagemaker_runtime.invoke_endpoint(
            EndpointName='churn-prediction-1782199981',
            ContentType='application/json',
            Body=json.dumps(body)
        )
        
        # Step 3: Get prediction result
        result = json.loads(response['Body'].read().decode())
        
        print("Prediction:", result)
        
        # Step 4: Return nice response
        return {
            'statusCode': 200,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps({
                'success': True,
                'prediction': result,
                'endpoint': 'churn-prediction-1782199981'
            })
        }
        
    except Exception as e:
        # If something goes wrong
        print("Error:", str(e))
        
        return {
            'statusCode': 500,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps({
                'success': False,
                'error': str(e)
            })
        }
