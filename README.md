PROJECT TITLE:
Automated Docker Image Deployment to Amazon ECR with Jenkins and Lambda Integration

Project Overview

This project implements an automated CI/CD pipeline using Jenkins, Docker, Amazon Elastic Container Registry (ECR), and AWS Lambda. The pipeline builds and tests a containerized Flask application, pushes the Docker image to Amazon ECR, and automatically deploys it to AWS Lambda.

Architecture

GitHub → Jenkins → Docker Build → Automated Testing → Amazon ECR → AWS Lambda

Technologies Used

- Git and GitHub
- Jenkins
- Docker
- Amazon ECR
- AWS Lambda
- AWS IAM
- Python 3.11
- Flask
- Linux

CI/CD Pipeline Stages

1. Source Code Checkout

Jenkins retrieves the latest application source code from the GitHub repository.

2. Docker Image Build

Jenkins builds a version-tagged Docker image using the AWS Lambda Python 3.11 base image.

3. Automated Application Testing

The pipeline runs the Docker container and validates the Flask application's health endpoint before deployment.

4. Push Docker Image to Amazon ECR

After successful testing, Jenkins authenticates with AWS and pushes the versioned Docker image to Amazon ECR.

5. Automated Deployment to AWS Lambda

Jenkins updates the AWS Lambda function with the newly pushed Docker image and waits for the deployment to complete.

Application Health Check

Endpoint: "/health"

HTTP Status: "200 OK"

Expected Response:

{
  "status": "healthy"
}

Key Features

- Automated CI/CD pipeline
- Docker containerization
- Automated application testing
- Versioned Docker images
- Amazon ECR integration
- Automated serverless deployment
- IAM-based access control
- Application health validation

Project Outcome

Successfully implemented and tested an end-to-end CI/CD pipeline that automates the building, testing, and deployment of a containerized Flask application to AWS Lambda.

Future Enhancements

- Automatic rollback on deployment failure
- CloudWatch monitoring and alerting
- API Gateway integration
- GitHub webhook-based automatic pipeline triggering

Project Screenshots

- Jenkins Successful Pipeline
  ![Jenkins Successful Pipeline](
  jenkins-success.png)
  
- Amazon ECR Repository
  ![Amazon ECR Repository](
  ecr-images.png)

- AWS Lambda Deployment
  ![AWS Lambda Deployment](
  lambda-deployment.png)

- Successful Lambda Health Test
![Successful Lambda Health Test](
lambda-health-test.png)
