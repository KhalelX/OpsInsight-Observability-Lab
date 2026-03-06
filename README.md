# OpsInsight - Observability Lab

Projeto de observabilidade completo utilizando **FastAPI, Prometheus, Grafana, Loki e Docker**.

Este laboratório simula uma stack moderna usada por times de **DevOps / SRE** para monitoramento de aplicações.

---

# Arquitetura

FastAPI → expõe métricas  
Prometheus → coleta métricas  
Grafana → visualização de dashboards  
Loki → agregação de logs  
Promtail → coleta logs dos containers  
Node Exporter → métricas do host  
cAdvisor → métricas de containers

---

# Stack

- Python (FastAPI)
- Prometheus
- Grafana
- Loki
- Promtail
- Docker
- Docker Compose

---

# Métricas Monitoradas

### API

- Request Rate
- Error Rate
- Latency p95

### Containers

- CPU Usage
- Memory Usage

### Infraestrutura

- Node Exporter Metrics
- Container Metrics (cAdvisor)

### Logs

- Logs centralizados via Loki
- Visualização via Grafana Explore

---

# Como rodar o projeto

Clone o repositório
