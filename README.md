# Cloud Infrastructure Monitoring & Alerting System

A containerized DevOps monitoring project built using Docker, Prometheus, Grafana, Python, Flask, and Node Exporter. The system collects application and infrastructure metrics, visualizes performance through interactive dashboards, and detects service failures using Prometheus alerting rules.

## Key Features

- Containerized application deployment using Docker.
- Multi-container orchestration using Docker Compose.
- Application metrics collection using Prometheus.
- Infrastructure monitoring using Node Exporter.
- Real-time monitoring dashboards using Grafana.
- HTTP request rate and response latency monitoring.
- Application health checks.
- Automated alert detection for application downtime.
- Incident simulation and service recovery testing.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python & Flask | Demo application and metrics endpoint |
| Docker | Application containerization |
| Docker Compose | Multi-container orchestration |
| Prometheus | Metrics collection and alert evaluation |
| Grafana | Monitoring dashboards and visualization |
| Node Exporter | System metrics collection |

## System Architecture

The project consists of four main services:

1. **Flask Demo API:** Exposes application endpoints and Prometheus metrics.
2. **Prometheus:** Scrapes metrics from the Flask application and Node Exporter every 5 seconds.
3. **Grafana:** Visualizes collected metrics through a provisioned monitoring dashboard.
4. **Node Exporter:** Exposes system metrics accessible from its container environment.

### Monitoring Workflow

- Flask Application → Prometheus → Grafana
- Node Exporter → Prometheus → Grafana

Prometheus also evaluates alerting rules to detect application downtime.

## Project Structure

```text
cloud-monitoring/
│
├── app/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── prometheus/
│   ├── prometheus.yml
│   └── alert.rules.yml
│
├── grafana/
│   ├── provisioning/
│   │   ├── datasources/
│   │   │   └── prometheus.yml
│   │   └── dashboards/
│   │       └── dashboard.yml
│   └── dashboards/
│       └── cloud-monitoring.json
│
├── docker-compose.yml
├── .gitignore
└── README.md
```

## Prerequisites

- Docker Desktop
- Docker Compose V2
- Git
- VS Code (recommended)
- A modern web browser

For Windows, ensure Docker Desktop is running with the Linux containers engine.

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/Isha4002/cloud-monitoring.git
cd cloud-monitoring
```

### 2. Start the Services

```bash
docker compose up --build -d
```

### 3. Verify Running Containers

```bash
docker compose ps
```

All four services should show as running.

### 4. Access the Applications

| Service | URL |
|---|---|
| Flask API | http://localhost:5000 |
| API Health Check | http://localhost:5000/health |
| Prometheus | http://localhost:9090 |
| Prometheus Targets | http://localhost:9090/targets |
| Prometheus Alerts | http://localhost:9090/alerts |
| Grafana | http://localhost:3000 |

**Grafana Login**

- Username: `admin`
- Password: `admin123`

Navigate to **Dashboards → Cloud Monitoring Demo**.

The Prometheus data source and dashboard are provisioned automatically.

## Generating Application Traffic

To generate sample application traffic, execute the following PowerShell command:

```powershell
1..50 | ForEach-Object {
    Invoke-WebRequest -UseBasicParsing http://localhost:5000/work | Out-Null
    Start-Sleep -Milliseconds 500
}
```

The generated traffic helps populate the monitoring dashboard.

## Metrics & Monitoring

Prometheus collects the following application metrics:

- `demo_http_requests_total` – Total HTTP requests.
- `demo_http_request_duration_seconds` – HTTP request duration histogram.
- `demo_simulated_load_percent` – Simulated application load.

Node Exporter provides system metrics such as CPU and memory information available within its monitoring environment.

### Example PromQL Query: HTTP Request Rate

```promql
sum(rate(demo_http_requests_total[1m]))
```

### Example PromQL Query: 95th Percentile Latency

```promql
histogram_quantile(
  0.95,
  sum(rate(demo_http_request_duration_seconds_bucket[5m])) by (le)
)
```

### Example PromQL Query: API Availability

```promql
up{job="demo-api"}
```

A value of `1` indicates that Prometheus can scrape the target successfully. A value of `0` indicates a failed scrape.

## Incident Simulation & Alerting

The project includes a Prometheus alert rule to detect application downtime.

**Alert: DemoApiTargetDown**

- Condition: `up{job="demo-api"} == 0`
- Evaluation wait: 15 seconds
- Severity: Critical

### Simulating an Application Failure

Stop the Flask application:

```powershell
docker compose stop demo-api
```

Wait for the configured alert duration.

Check the Prometheus Alerts page:

http://localhost:9090/alerts

The `DemoApiTargetDown` alert should transition to FIRING.

### Recovering the Application

Restart the service:

```powershell
docker compose start demo-api
```

Verify recovery:

http://localhost:9090/targets

The API target should return to UP.

This demonstrates basic service failure detection, alert evaluation, troubleshooting, and recovery.

**Note:** Prometheus evaluates the alert rules, but this project does not currently configure external email or SMS notifications.

## Useful Docker Commands

View running containers:

```powershell
docker compose ps
```

View all service logs:

```powershell
docker compose logs -f
```

View Prometheus logs:

```powershell
docker compose logs -f prometheus
```

View Grafana logs:

```powershell
docker compose logs -f grafana
```

Restart services:

```powershell
docker compose restart
```

Stop and remove containers:

```powershell
docker compose down
```

Remove containers and stored volumes:

```powershell
docker compose down -v
```

**Warning:** The last command deletes the named Prometheus and Grafana data volumes.

## Troubleshooting

| Issue | Possible Solution |
|---|---|
| Docker daemon unavailable | Start Docker Desktop |
| Port already in use | Check ports 3000, 5000, 9090 and 9100 |
| Grafana dashboard shows no data | Verify Prometheus targets and data source |
| Prometheus target is DOWN | Check application container logs |
| Grafana login failure | Verify the configured credentials |
| Windows system metrics differ | Node Exporter may report Docker Desktop VM/container metrics rather than all Windows host metrics |

Useful diagnostic command:

```powershell
docker compose logs -f
```

## Key DevOps Concepts Demonstrated

- Containerization and orchestration
- Infrastructure monitoring
- Metrics collection and visualization
- Prometheus Query Language (PromQL)
- Application health monitoring
- Alert rules and failure detection
- Incident simulation and recovery
- Docker networking and service communication
- Monitoring configuration through provisioning

## Future Improvements

- Configure email or messaging-based alert notifications.
- Add centralized logging using the ELK Stack.
- Introduce CI/CD automation using GitHub Actions.
- Deploy the monitoring stack to AWS.
- Add secure credentials and production-ready configurations.

---

**Author:** Isha Pal

**GitHub:** https://github.com/Isha4002

**Project:** Cloud Infrastructure Monitoring & Alerting System
6. How you tested an incident by stopping and restarting the API.

## Important

This is a local learning and portfolio project, not a production-hardened monitoring stack. The Grafana credentials are demo credentials. Do not expose the services publicly with these settings.
