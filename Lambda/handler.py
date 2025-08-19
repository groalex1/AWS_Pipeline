import json

def lambda_handler(event, context):
    # Simple echo back function
    message = event.get("message", "Hello from Lambda!")

    return {
        "statusCode": 200,
        "body": json.dumps({"message": message})
    }
