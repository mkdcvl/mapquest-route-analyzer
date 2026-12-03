pipeline {
    agent any

    stages {
        stage('Environment Check') {
            steps {
                bat 'git --version'
                bat 'python --version'
            }
        }

        stage('Build Verification') {
            steps {
                echo 'Repository successfully connected!'
            }
        }
    }

    post {
        success {
            echo 'Pipeline completed successfully!'
        }
        failure {
            echo 'Pipeline failed!'
        }
    }
}
