pipeline {
    agent any

    triggers {
        pollSCM('H/2 * * * *')
    }
    environment {
        APP_NAME = "flask-demo"
    }
    stages {
        stage('Build'){
        	steps {
        		echo "Build: ${APP_NAME}, bild #${BUILD_NUMBER}"
        		sh "ls -la"
			}        	
        }
        stage("Test"){
        	steps {
        		sh "test -f README.md"
        	}
        }
        stage("Deploy"){
        	steps{
        		echo "Deploy hali yo'q"
        	}
        }
        
    }
    post {
    	success {echo "SUCCESS: pipline otdi"}
    	failure {echo "FAILURE: console logni oqing"}
    }

}
