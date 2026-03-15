pipeline {
    agent any

    environment {
        IMAGE_NAME = "event-flow-app"
        DOCKER_REPO = "your-dockerhub-or-ecr-repo"
    }

    stages {

        stage('Clone Repository') {
            steps {
                git branch: 'main', url: 'https://github.com/YOUR_USERNAME/event-flow-app.git'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh '''
                docker build -t $IMAGE_NAME .
                '''
            }
        }

        stage('Trivy Security Scan') {
            steps {
                sh '''
                trivy image $IMAGE_NAME
                '''
            }
        }

        stage('Tag Docker Image') {
            steps {
                sh '''
                docker tag $IMAGE_NAME $DOCKER_REPO:$BUILD_NUMBER
                '''
            }
        }

        stage('Push Image') {
            steps {
                sh '''
                docker push $DOCKER_REPO:$BUILD_NUMBER
                '''
            }
        }

    }

    post {
        success {
            echo "Pipeline executed successfully!"
        }
        failure {
            echo "Pipeline failed!"
        }
    }
}