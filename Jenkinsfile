pipeline {
    agent any

    environment {
        IMAGE_NAME = 'flask-ecr-lambda'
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
                sh 'docker build -t flask-ecr-lambda:${BUILD_NUMBER} .'
            }
        }

        stage('Test Docker Image') {
            steps {
                sh 'docker run -d --name flask-test -p 5001:5000 flask-ecr-lambda:${BUILD_NUMBER}'
                sh 'sleep 5'
                sh 'curl -f http://localhost:5001/health'
                sh 'docker rm -f flask-test'
            }
        }
    }
}
