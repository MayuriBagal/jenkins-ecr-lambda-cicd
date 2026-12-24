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
                sh "docker build --platform linux/amd64 --provenance=false -t ${IMAGE_NAME}:${BUILD_NUMBER} ."
            }
        }

        stage('Test Docker Image') {
            steps {
                script {
                    def testName = "flask-test-${BUILD_NUMBER}"
                    try {
                        sh "docker run -d --name ${testName} flask-ecr-lambda:${BUILD_NUMBER}"
                        sh 'sleep 5'
                        sh "docker exec ${testName} python -c 'import urllib.request; print(urllib.request.urlopen(\"http://localhost:5000/health\").read().decode())'"
                     } finally {
                        sh "docker rm -f ${testName} || true"
                     }
                     }
            }
        }
    }
}
