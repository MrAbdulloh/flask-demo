pipeline {
    agent any

	options {
		timeout(time: 15, unit: "MINUTES")
		buildDiscarder(logRotator(numToKeepStr: "20"))
		disableConcurrentBuilds()
		timestamps()
	}
	
    triggers {
        pollSCM('H/2 * * * *')
    }

	environment {
		IMAGE = "fast-demo:${BUILD_NUMBER}"
		SMOKE = "flask-demo-smoke"
	}
    
    stages {
	        stage("Checks") {
            parallel {
                stage("Lint") {
                    steps {
                        sh """
                            docker run --rm -u "\$(id -u):\$(id -g)" -e HOME=/tmp -v "\$PWD":/app -w /app python:3.12-slim \
                                sh -c "pip install -q --user --disable-pip-version-check --no-warn-script-location ruff && python -m ruff check ."
                        """
                    }
                }
                stage("Test") {
                    steps {
                        sh """
                            docker run --rm -u "\$(id -u):\$(id -g)" -e HOME=/tmp -v "\$PWD":/app -w /app python:3.12-slim \
                                sh -c "pip install -q --user --disable-pip-version-check --no-warn-script-location -r requirements-dev.txt && python -m pytest -q --junitxml=reports/junit.xml"
                        """
                    }
                    post {
                        always {
                            junit "reports/*.xml"
                        }
                    }
                }
            }
        }
    
		stage("Test") {
			steps {
                sh """
                    docker run --rm -v "\$PWD":/app -w /app \
                        -e PYTHONDONTWRITEBYTECODE=1 \
                        python:3.12-slim \
                        sh -c "pip install -q --root-user-action=ignore --disable-pip-version-check -r requirements-dev.txt && python -m pytest -q --junitxml=reports/junit.xml"
				"""
			}
		}
		stage("Build"){
			steps {
                sh "docker build --build-arg APP_VERSION=${BUILD_NUMBER} -t ${IMAGE} -t flask-demo:latest ."

			}
		}
		stage("Smoke test"){
			steps {
				sh "docker run -d --name ${SMOKE} -p 5001:5000 ${IMAGE}"
				sh "sleep 3"
				sh "curl -fsS http://localhost:5001/health"
			}
		}
    }
    post {
    	always {
    		sh "docker rm -f ${SMOKE}"
    		junit "reports/*.xml"
    	}
    	success {echo "SUCCESS: Image tayyor ${IMAGE}"}
    	failure {echo "FAILURE: console logni oqing"}
    }

}
