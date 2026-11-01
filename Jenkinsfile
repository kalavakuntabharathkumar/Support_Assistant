pipeline {
 agent any
 stages {
  stage('Backend tests') { steps { sh 'python3 -m venv .venv && . .venv/bin/activate && pip install -r backend/requirements.txt && PYTHONPATH=backend pytest backend/tests' } }
  stage('Frontend build') { steps { dir('frontend') { sh 'npm install && npm run build' } } }
  stage('Archive') { steps { sh 'tar -czf support-assistant-${BUILD_NUMBER}.tar.gz backend frontend/dist schema.sql Jenkinsfile'; archiveArtifacts artifacts:'support-assistant-*.tar.gz',fingerprint:true } }
 }
}