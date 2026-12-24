pipeline {
    agent any

    environment {
        AWS_REGION = 'us-east-1'
        ECR_REPO = 'flask-ecr-lambda'
        AWS_CREDENTIALS = 'aws-ecr-credentials'
        IMAGE_TAG = "${BUILD_NUMBER}"
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('AWS ECR Login') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: "${AWS_CREDENTIALS}",
                        usernameVariable: 'AWS_ACCESS_KEY_ID',
                        passwordVariable: 'AWS_SECRET_ACCESS_KEY'
                    )
                ]) {
                    sh '''
                        set -e

                        export AWS_DEFAULT_REGION=$AWS_REGION

                        AWS_ACCOUNT_ID=$(aws sts get-caller-identity \
                            --query Account --output text)

                        ECR_URI=$AWS_ACCOUNT_ID.dkr.ecr.$AWS_REGION.amazonaws.com/$ECR_REPO

                        aws ecr get-login-password --region $AWS_REGION |
                        docker login --username AWS --password-stdin \
                            $AWS_ACCOUNT_ID.dkr.ecr.$AWS_REGION.amazonaws.com

                        echo "ECR Login Successful"
                    '''
                }
            }
        }

        stage('Build Docker Image') {
            steps {
                sh '''
                    set -e

                    docker build \
                        --platform linux/amd64 \
                        --provenance=false \
                        -t $ECR_REPO:$IMAGE_TAG .
                '''
            }
        }

        stage('Test Docker Image') {
            steps {
                sh '''
                    set -e

                    CONTAINER_NAME=flask-test-$BUILD_NUMBER

                    docker rm -f $CONTAINER_NAME 2>/dev/null || true

                    docker run -d \
                        --name $CONTAINER_NAME \
                        $ECR_REPO:$IMAGE_TAG

                    sleep 5

                    docker exec $CONTAINER_NAME python -c '
import json
import urllib.request
import time

event = {
    "version": "2.0",
    "routeKey": "GET /health",
    "rawPath": "/health",
    "rawQueryString": "",
    "headers": {
        "host": "localhost"
    },
    "requestContext": {
        "http": {
            "method": "GET",
            "path": "/health",
            "sourceIp": "127.0.0.1",
            "userAgent": "Jenkins"
        }
    },
    "isBase64Encoded": False
}

payload = json.dumps(event).encode()

for attempt in range(10):
    try:
        request = urllib.request.Request(
            "http://localhost:8080/2015-03-31/functions/function/invocations",
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST"
        )

        with urllib.request.urlopen(request, timeout=10) as response:
            result = json.loads(response.read().decode())
            print(result)

            assert result["statusCode"] == 200
            assert "healthy" in result["body"]
            break

    except Exception as error:
        if attempt == 9:
            raise error
        time.sleep(2)

print("Lambda Health Test Passed")
'
                '''
            }
        }

        stage('Push Image to ECR') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: "${AWS_CREDENTIALS}",
                        usernameVariable: 'AWS_ACCESS_KEY_ID',
                        passwordVariable: 'AWS_SECRET_ACCESS_KEY'
                    )
                ]) {
                    sh '''
                        set -e

                        export AWS_DEFAULT_REGION=$AWS_REGION

                        AWS_ACCOUNT_ID=$(aws sts get-caller-identity \
                            --query Account --output text)

                        ECR_URI=$AWS_ACCOUNT_ID.dkr.ecr.$AWS_REGION.amazonaws.com/$ECR_REPO

                        docker tag $ECR_REPO:$IMAGE_TAG $ECR_URI:$IMAGE_TAG

                        docker push $ECR_URI:$IMAGE_TAG

                        echo "Image Successfully Pushed to ECR"
                        echo "Image Tag: $IMAGE_TAG"
                    '''
                }
            }
        }
    }

    post {
        always {
            sh '''
                docker logs flask-test-$BUILD_NUMBER 2>/dev/null || true

                docker rm -f flask-test-$BUILD_NUMBER 2>/dev/null || true

                docker rmi $ECR_REPO:$IMAGE_TAG 2>/dev/null || true
            '''
        }

        success {
            echo 'Jenkins CI/CD Pipeline Successful!'
        }

        failure {
            echo 'Jenkins CI/CD Pipeline Failed!'
        }
    }
}
