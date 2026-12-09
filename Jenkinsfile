
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Retrieving source code from GitHub'
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                python3 -m venv .venv-ci
                .venv-ci/bin/python -m pip install pytest
                '''
            }
        }

        stage('Unit Testing') {
            steps {
                sh '''
                .venv-ci/bin/python -m pytest -v
                '''
            }
        }
    }

    post {
        success {
            echo 'All unit tests passed successfully!'
        }

        failure {
            echo 'Unit testing failed. Please fix the errors.'
        }
    }
}
