pipeline {
    agent any

    stages {
        stage('Construcción (Build)') {
            steps {
                sh 'docker build -t securedev-app:latest .'
            }
        }

        stage('Revisión de Seguridad Estática (SAST)') {
            steps {
                sh 'docker run --rm securedev-app:latest sh -c "pip install -q bandit && bandit -r vulnerable_xss_flask.py || true"'
            }
        }

        stage('Despliegue (Deploy)') {
            steps {
                sh '''
                    docker rm -f securedev-app || true
                    docker run -d --name securedev-app --network devsecops-net -p 5000:5000 securedev-app:latest
                    sleep 3
                '''
            }
        }

        stage('Pruebas Automatizadas DAST (OWASP ZAP)') {
            steps {
                sh '''
                    chmod 777 /zap_reports
                    docker run --rm --network devsecops-net -v zap_reports:/zap/wrk:rw \
                        ghcr.io/zaproxy/zaproxy:stable zap-full-scan.py \
                        -t "http://securedev-app:5000/?input=test" \
                        -m 1 -r zap_report.html || true
                    cp /zap_reports/zap_report.html .
                '''
            }
            post {
                always {
                    archiveArtifacts artifacts: 'zap_report.html', fingerprint: true
                }
            }
        }
    }
}
