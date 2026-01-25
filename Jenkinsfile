pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main', url: 'https://github.com/ansath7/ThameenAnsari.git'
            }
        }

        stage('Test') {
            steps {
                // Create virtual env
                sh 'python3 -m venv venv'
                // Install pytest
                sh './venv/bin/pip install pytest'
                // Run tests
                sh './venv/bin/pytest test_calculator.py'
            }
        }

        stage('Package') {
            steps {
                // Install the 'wheel' package required for building
                sh './venv/bin/pip install wheel'
                
                // Run setup.py using the virtual environment's python
                sh './venv/bin/python3 setup.py bdist_wheel'
            }
        }
    }
}
