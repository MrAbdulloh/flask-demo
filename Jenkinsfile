pipeline {
    agent any

	options {
		timeout(time: 15, unit: "MINUTES")
		buildDiscarder(logRotator(numToKeepStr: "20"))
		disableConcurrentBuilds()
		timestamps()
	}
	parameters {
		choice(name: "ENV", choices: ["dev", "stage", "prod"], description: "Qaysi muhidda")
		booleanParam(name: "RUN_SMOKE", defaultValue: true, description: "Smoke test ishlasinmi")
	}
	
    triggers {
        pollSCM('H/2 * * * *')
    }

	environment {
		IMAGE = "fast-demo:${BUILD_NUMBER}"
		SMOKE = "flask-demo-smoke"
		REGISTRY = "localhost:5000"
	}
    
    stages {
    
		stage("Test") {
			steps {
				echo "ENV=${params.ENV} RUN_SMOKE=${params.RUN_SMOKE}"
				sh "echo Muhit: ${params.ENV}"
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
		stage("Secret demo"){
			steps {
				withCredentials([string(credentialsId: "demo-token", variable: "TOKEN")]){
					sh 'echo "token: $TOKEN"'
					sh 'echo "uzunligi: ${#TOKEN}"'
				}
			}
		}
		stage("Smoke test"){
			when{expression {params.RUN_SMOKE} }
			steps {
				sh "docker run -d --name ${SMOKE} -p 5001:5000 ${IMAGE}"
				sh "sleep 3"
				sh "curl -fsS http://localhost:5001/health"
			}
		}
		stage("Push"){
			steps{
				//  withCredentials([usernamePassword(credentialsId: "registry-creds", usernameVariable: "REG_USER", passwordVariable: "REG_PASS")]){
				// 	sh 'echo "$REG_PASS" | docker login "$REGISTRY" -u "REG_USER" --password-stdin'
				// }
				// sh "docker tag ${IMAGE} ${REGISTRY}/${IMAGE}"
				// sh "docker push ${REGISTRY}/${IMAGE}"

				                
                withCredentials([usernamePassword(credentialsId: "registry-creds",
                                                  usernameVariable: "REG_USER",
                                                  passwordVariable: "REG_PASS")]) {
                    sh 'echo "$REG_PASS" | docker login "$REGISTRY" -u "$REG_USER" --password-stdin'
                }
                
                sh "docker tag ${IMAGE} ${REGISTRY}/${IMAGE}"

                sh "docker push ${REGISTRY}/${IMAGE}"
			}
		}
    }
    post {
    	always {
    		sh "docker rm -f ${SMOKE}"
    		sh "docker logout ${REGISTRY} || true"
            sh "docker rmi ${REGISTRY}/${IMAGE} || true"
    	    sh '''
                docker images fast-demo --format "{{.Tag}}" | sort -n | head -n -10 \
                  | xargs -r -I{} docker rmi fast-demo:{} || true
            '''
    		junit "reports/*.xml"
    	}
    	success {echo "SUCCESS: Image tayyor ${IMAGE}"}
    	failure {echo "FAILURE: console logni oqing"}
    }

}
