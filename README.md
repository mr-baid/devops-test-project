# 📖 Документация решения

## 🧠 Архитектура

Кластер Kubernetes:
- k8s-master
- k8s-worker1
- k8s-worker2

Runtime:
- containerd

Сеть:
- Flannel (10.244.0.0/16)

Ingress:
- nginx ingress controller

---

## ⚙️ Ansible

Плейбук выполняет:
- настройку системы
- установку containerd
- установку Kubernetes (offline)
- инициализацию кластера
- подключение worker нод

Особенность:
- установка пакетов через локальные .deb (обход CDN ограничений)

---

## 🐳 Docker

- простой Python HTTP сервер
- healthcheck endpoint
- сборка и тест через bash-скрипт

---

## ☸️ Kubernetes

### Deployment
- 3 реплики
- liveness/readiness probes

### Service
- ClusterIP

### Ingress
- доступ через app.demo.local

---

## ⚠️ Решенные проблемы

### 1. CDN Kubernetes недоступен
Решение:
- скачивание .deb вручную
- установка через dpkg

---

### 2. ImagePullBackOff
Причина:
- отсутствует registry

Решение:
- загрузка образа в containerd:
```bash
ctr -n k8s.io images import