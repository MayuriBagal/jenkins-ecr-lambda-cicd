pipeline {
    agent any

    environment {
        IMAGE_NAME = 'flask-ecr-lambda'
        AWS_DEFAULT_REGION = 'us-east-1'
        ECR_REPOSITORY = 'flask-ecr-lambda'
    }

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/MayuriBagal/jenkins-ecr-lambda-cicd.git'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh '''
                    docker build \
                    --platform linux/amd64 \
                    --provenance=false \
                    -t ${IMAGE_NAME}:${BUILD_NUMBER} .
                '''
            }
        }

        stage('Test Docker Image') {
            steps {
                script {
                    def testName = "flask-test-${BUILD_NUMBER}"

                    try {
                        sh """
                            docker run -d --name ${testName} \
                            -p 9000:8080 \
                            ${IMAGE_NAME}:${BUILD_NUMBER}
                        """

                        sh 'sleep 5'

                        sh '''
                            curl -s -X POST \
                            http://host.docker.internal:9000/2015-03-31/functions/function/invocations \
                            -d '{"version":"2.0","routeKey":"GET /health","rawPath":"/health","rawQueryString":"","headers":{},"requestContext":{"http":{"method":"GET","path":"/health"}},"isBase64Encoded":false}' \
                            | grep healthy
                        '''
                    } finally {
                        sh "docker rm -f ${testName} || true"
                    }
                }
            }
        }

        stage('Push Image to AWS ECR') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'aws-ecr-credentials',
                    usernameVariable: 'AWS_ACCESS_KEY_ID',
                    passwordVariable: 'AWS_SECRET_ACCESS_KEY'
                )]) {
                    sh '''
                        AWS_ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)

                        ECR_URI="${AWS_ACCOUNT_ID}.dkr.ecr.us-east-1.amazonaws.com"

                        aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin $ECR_URI

                        docker tag ${IMAGE_NAME}:${BUILD_NUMBER} ${ECR_URI}/${ECR_REPOSITORY}:${BUILD_NUMBER}

                        docker push ${ECR_URI}/${ECR_REPOSITORY}:${BUILD_NUMBER}
                    '''
                }
            }
        }
    }
}
