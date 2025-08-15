<<<<<<< HEAD
# Serverless Telegram FAQ Bot using AWS

A simple, serverless FAQ bot built with AWS Lambda, API Gateway, DynamoDB, and integrated with Telegram.

## Project Overview

This project demonstrates how to build a serverless chatbot that can answer frequently asked questions. Users interact with the bot via Telegram. The bot backend is hosted on AWS, leveraging several services for a scalable and cost-effective solution.

### How it Works

1.  A user sends a question to the Telegram bot.
2.  A Python script (`test.py`) running on a local machine or a server polls the Telegram API for new messages.
3.  When a new message is received, the script sends the user's question to an AWS API Gateway endpoint.
4.  API Gateway triggers an AWS Lambda function.
5.  The Lambda function queries a DynamoDB table to find the answer corresponding to the question.
6.  The answer is returned to the API Gateway, then to the Python script.
7.  The script sends the answer back to the user on Telegram.

## Components

-   **Telegram Bot**: The user-facing interface.
-   **`test.py`**: The bot client. It polls Telegram for messages and communicates with the AWS backend.
-   **AWS API Gateway**: Provides an HTTP endpoint to trigger the Lambda function.
-   **AWS Lambda**: The core logic of the bot. It processes the question and fetches the answer.
-   **AWS DynamoDB**: A NoSQL database used to store the question-and-answer pairs.
-   **`note.py`**: A utility script to populate the DynamoDB table with initial data.

## Setup and Installation

### Prerequisites

-   Python 3.x
-   An AWS Account
-   A Telegram Account
-   AWS CLI configured locally (for `note.py`)

### 1. AWS Setup

#### a. Create DynamoDB Table

1.  Go to the DynamoDB console in your AWS account.
2.  Click **Create table**.
3.  Table name: `FAQTable`
4.  Primary key: `question` (Type: String)
5.  Click **Create table**.

#### b. Populate DynamoDB Table

1.  Ensure your AWS credentials are configured for `boto3` to use. You can do this by setting up the AWS CLI with `aws configure`.
2.  Install the required Python library:
    ```bash
    pip install boto3
    ```
3.  Run the `note.py` script to populate the table with sample FAQs.
    ```bash
    python note.py
    ```

#### c. Create Lambda Function

1.  Go to the AWS Lambda console.
2.  Click **Create function**.
3.  Select **Author from scratch**.
4.  Function name: e.g., `faqBotFunction`
5.  Runtime: **Python 3.9** or newer
6.  Architecture: **x86_64**
7.  Permissions: Create a new role with basic Lambda permissions. We will attach the DynamoDB policy later.
8.  Click **Create function**.

9.  In the function's configuration, go to **Permissions** and click on the role name to open the IAM console.
10. Attach the `AmazonDynamoDBReadOnlyAccess` policy to this role to allow the Lambda to read from your `FAQTable`.

11. Go back to the Lambda function's **Code** tab and paste the following code. This code receives a question, queries DynamoDB, and returns the answer.

    ```python
    # lambda_function.py
    import json
    import boto3

    dynamodb = boto3.resource('dynamodb')
    table = dynamodb.Table('FAQTable')

    def lambda_handler(event, context):
        try:
            # API Gateway may wrap the request body in a string
            if isinstance(event.get('body'), str):
                body = json.loads(event['body'])
            else:
                body = event.get('body', {})

            question = body.get('question')

            if not question:
                return {
                    'statusCode': 400,
                    'body': json.dumps({'error': 'Question not provided.'})
                }

            # Case-insensitive query
            response = table.get_item(Key={'question': question.lower()})

            if 'Item' in response:
                answer = response['Item']['answer']
            else:
                answer = "Sorry, I don't have an answer for that. Please try asking another question."

            return {
                'statusCode': 200,
                'headers': {
                    'Content-Type': 'application/json'
                },
                'body': json.dumps({'answer': answer})
            }
        except Exception as e:
            print(e)
            return {
                'statusCode': 500,
                'body': json.dumps({'error': 'An internal error occurred.'})
            }
    ```

#### d. Create API Gateway

1.  Go to the API Gateway console.
2.  Click **Create API**.
3.  Choose **REST API** and click **Build**.
4.  Protocol: **REST**
5.  Create new API: **New API**
6.  API name: e.g., `faqApi`
7.  Endpoint Type: **Regional**
8.  Click **Create API**.

9.  In your new API, from the **Actions** dropdown, select **Create Resource**.
10. Resource Name: `FAQ`
11. Click **Create Resource**.

12. With the `/FAQ` resource selected, from the **Actions** dropdown, select **Create Method**.
13. Choose **POST** from the dropdown and click the checkmark.
14. Integration type: **Lambda Function**
15. Use Lambda Proxy integration: **Checked**
16. Lambda Region: Your region (e.g., `ap-south-1`)
17. Lambda Function: `faqBotFunction` (or the name you chose)
18. Click **Save**. Grant API Gateway permission to invoke your Lambda function when prompted.

19. From the **Actions** dropdown, select **Deploy API**.
20. Deployment stage: **[New Stage]**
21. Stage name: `prod`
22. Click **Deploy**.

23. You will be taken to the Stage Editor. Copy the **Invoke URL**. It will look something like `https://<api-id>.execute-api.<region>.amazonaws.com/prod`. Append your resource path to it: `https://<api-id>.execute-api.<region>.amazonaws.com/prod/FAQ`. This is your `FAQ_API_URL`.

### 2. Bot Client Setup

1.  **Get a Telegram Bot Token**:
    -   Open Telegram and search for `@BotFather`.
    -   Start a chat and send `/newbot`.
    -   Follow the instructions to create a new bot.
    -   BotFather will give you a token. This is your `BOT_TOKEN`.

2.  **Configure `test.py`**:
    -   Open `test.py`.
    -   Replace the placeholder value for `BOT_TOKEN` with your actual token.
    -   Replace the placeholder value for `FAQ_API_URL` with the **Invoke URL** you got from API Gateway.

3.  **Install Dependencies**:
    ```bash
    pip install requests
    ```

4.  **Run the Bot**:
    ```bash
    python test.py
    ```

Your bot is now running! Open Telegram, find your bot, and start asking it questions from the `faq_items` list in `note.py`.

## File Descriptions

-   `note.py`: A script to seed the DynamoDB `FAQTable` with sample questions and answers.
-   `test.py`: The main Telegram bot client. It polls for new messages from users and uses the FAQ API to get answers.
-   `README.md`: This file.
=======
# AWS FAQ Telegram Bot

A simple, serverless FAQ bot built with AWS Lambda, API Gateway, DynamoDB, and integrated with Telegram.

## Project Overview

This project demonstrates how to build a serverless chatbot that can answer frequently asked questions. Users interact with the bot via Telegram. The bot backend is hosted on AWS, leveraging several services for a scalable and cost-effective solution.

### How it Works

1.  A user sends a question to the Telegram bot.
2.  A Python script (`test.py`) running on a local machine or a server polls the Telegram API for new messages.
3.  When a new message is received, the script sends the user's question to an AWS API Gateway endpoint.
4.  API Gateway triggers an AWS Lambda function.
5.  The Lambda function queries a DynamoDB table to find the answer corresponding to the question.
6.  The answer is returned to the API Gateway, then to the Python script.
7.  The script sends the answer back to the user on Telegram.

## Components

-   **Telegram Bot**: The user-facing interface.
-   **`test.py`**: The bot client. It polls Telegram for messages and communicates with the AWS backend.
-   **AWS API Gateway**: Provides an HTTP endpoint to trigger the Lambda function.
-   **AWS Lambda**: The core logic of the bot. It processes the question and fetches the answer.
-   **AWS DynamoDB**: A NoSQL database used to store the question-and-answer pairs.
-   **`note.py`**: A utility script to populate the DynamoDB table with initial data.

## Setup and Installation

### Prerequisites

-   Python 3.x
-   An AWS Account
-   A Telegram Account
-   AWS CLI configured locally (for `note.py`)

### 1. AWS Setup

#### a. Create DynamoDB Table

1.  Go to the DynamoDB console in your AWS account.
2.  Click **Create table**.
3.  Table name: `FAQTable`
4.  Primary key: `question` (Type: String)
5.  Click **Create table**.

#### b. Populate DynamoDB Table

1.  Ensure your AWS credentials are configured for `boto3` to use. You can do this by setting up the AWS CLI with `aws configure`.
2.  Install the required Python library:
    ```bash
    pip install boto3
    ```
3.  Run the `note.py` script to populate the table with sample FAQs.
    ```bash
    python note.py
    ```

#### c. Create Lambda Function

1.  Go to the AWS Lambda console.
2.  Click **Create function**.
3.  Select **Author from scratch**.
4.  Function name: e.g., `faqBotFunction`
5.  Runtime: **Python 3.9** or newer
6.  Architecture: **x86_64**
7.  Permissions: Create a new role with basic Lambda permissions. We will attach the DynamoDB policy later.
8.  Click **Create function**.

9.  In the function's configuration, go to **Permissions** and click on the role name to open the IAM console.
10. Attach the `AmazonDynamoDBReadOnlyAccess` policy to this role to allow the Lambda to read from your `FAQTable`.

11. Go back to the Lambda function's **Code** tab and paste the following code. This code receives a question, queries DynamoDB, and returns the answer.

    ```python
    # lambda_function.py
    import json
    import boto3

    dynamodb = boto3.resource('dynamodb')
    table = dynamodb.Table('FAQTable')

    def lambda_handler(event, context):
        try:
            # API Gateway may wrap the request body in a string
            if isinstance(event.get('body'), str):
                body = json.loads(event['body'])
            else:
                body = event.get('body', {})

            question = body.get('question')

            if not question:
                return {
                    'statusCode': 400,
                    'body': json.dumps({'error': 'Question not provided.'})
                }

            # Case-insensitive query
            response = table.get_item(Key={'question': question.lower()})

            if 'Item' in response:
                answer = response['Item']['answer']
            else:
                answer = "Sorry, I don't have an answer for that. Please try asking another question."

            return {
                'statusCode': 200,
                'headers': {
                    'Content-Type': 'application/json'
                },
                'body': json.dumps({'answer': answer})
            }
        except Exception as e:
            print(e)
            return {
                'statusCode': 500,
                'body': json.dumps({'error': 'An internal error occurred.'})
            }
    ```

#### d. Create API Gateway

1.  Go to the API Gateway console.
2.  Click **Create API**.
3.  Choose **REST API** and click **Build**.
4.  Protocol: **REST**
5.  Create new API: **New API**
6.  API name: e.g., `faqApi`
7.  Endpoint Type: **Regional**
8.  Click **Create API**.

9.  In your new API, from the **Actions** dropdown, select **Create Resource**.
10. Resource Name: `FAQ`
11. Click **Create Resource**.

12. With the `/FAQ` resource selected, from the **Actions** dropdown, select **Create Method**.
13. Choose **POST** from the dropdown and click the checkmark.
14. Integration type: **Lambda Function**
15. Use Lambda Proxy integration: **Checked**
16. Lambda Region: Your region (e.g., `ap-south-1`)
17. Lambda Function: `faqBotFunction` (or the name you chose)
18. Click **Save**. Grant API Gateway permission to invoke your Lambda function when prompted.

19. From the **Actions** dropdown, select **Deploy API**.
20. Deployment stage: **[New Stage]**
21. Stage name: `prod`
22. Click **Deploy**.

23. You will be taken to the Stage Editor. Copy the **Invoke URL**. It will look something like `https://<api-id>.execute-api.<region>.amazonaws.com/prod`. Append your resource path to it: `https://<api-id>.execute-api.<region>.amazonaws.com/prod/FAQ`. This is your `FAQ_API_URL`.

### 2. Bot Client Setup

1.  **Get a Telegram Bot Token**:
    -   Open Telegram and search for `@BotFather`.
    -   Start a chat and send `/newbot`.
    -   Follow the instructions to create a new bot.
    -   BotFather will give you a token. This is your `BOT_TOKEN`.

2.  **Configure `test.py`**:
    -   Open `test.py`.
    -   Replace the placeholder value for `BOT_TOKEN` with your actual token.
    -   Replace the placeholder value for `FAQ_API_URL` with the **Invoke URL** you got from API Gateway.

3.  **Install Dependencies**:
    ```bash
    pip install requests
    ```

4.  **Run the Bot**:
    ```bash
    python test.py
    ```

Your bot is now running! Open Telegram, find your bot, and start asking it questions from the `faq_items` list in `note.py`.

## File Descriptions

-   `note.py`: A script to seed the DynamoDB `FAQTable` with sample questions and answers.
-   `test.py`: The main Telegram bot client. It polls for new messages from users and uses the FAQ API to get answers.
-   `README.md`: This file.
>>>>>>> 2dff53d (v1)
