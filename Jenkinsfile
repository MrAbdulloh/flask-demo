pipeline {
    agent any

    triggers {
        pollSCM('H/2 * * * *')
    }
    stages {
		stage("Test") {
			steps {
                sh """
                    docker run --rm -v "\$PWD":/app -w /app \
                        -e PYTHONDONTWRITEBYTECODE=1 \
                        python:3.12-slim \
                        sh -c "pip install -q --root-user-action=ignore --disable-pip-version-check -r requirements-dev.txt && python -m pytest -q -p no:cacheprovider"
				"""
			}
		}
		stage("test2"){
			steps{
				sh "ls -la"
			}
		}               
		stage("test3"){
			steps {
				sh
				"""
				free -h
				"""
			}
		}
		stage("test4"){
			steps {
				sh "echo 'hello world'"
			}
		}
    }
    post {
    	success {echo "SUCCESS: pipline otdi"}
    	failure {echo "FAILURE: console logni oqing"}
    }

}
