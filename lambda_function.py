import json

def lambda_handler(event, context):

    student = {
        "name": "Saurabh Singh",
        "college": "RBMI College of Engineering and Technology",
        "course": "B.Tech CSE",
        "year": "4th Year"
    }

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps(student)
    }