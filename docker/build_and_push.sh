#!/usr/bin/bash
set -e

VERSION=${1:-v1.0.0}
IMAGE=my-app:${VERSION}

echo "[1] Build image"
docker build -t $IMAGE ~/devops-test/docker/app

echo "[2] Run test container"
docker rm -f app-test >/dev/null 2>&1 || true
docker run -d --name app-test -p 8081:8080 $IMAGE

sleep 3

echo "[3] Test endpoints"
curl -fs http://localhost:8081/
printf "\n"
curl -fs http://localhost:8081/health

echo
echo "[4] Tests passed"

# заглушка вместо реального registry push
echo "docker push $IMAGE"

docker rm -f app-test >/dev/null