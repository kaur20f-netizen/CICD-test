pipeline {
    agent any
    options { disableConcurrentBuilds() }
    stages {
        stage('Build') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/pip install -r requirements-dev.txt
                '''
            }
        }
        stage('Unit Test') {
            steps {
                sh '.venv/bin/python -m pytest --junitxml=reports/results.xml'
            }
        }
    }
    post {
        always {
            junit allowEmptyResults: true, testResults: 'reports/results.xml'
        }
    }
}
