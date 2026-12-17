# Cloud Infrastructure Monitoring & Alerting

A beginner-friendly DevOps portfolio project demonstrating containerized deployment, metrics collection, dashboards, and basic alert rules.

## Architecture

- **Flask demo API** exposes `/health` and Prometheus metrics at `/metrics`.
- **Prometheus** scrapes the API and Node Exporter every 5 seconds.
- **Grafana** is provisioned with a Prometheus data source and a starter dashboard.
- **Node Exporter** exposes host-level metrics available to its container.

## Prerequisites

- Docker Desktop installed and running (Windows users: use the Linux containers engine).
- Docker Compose v2 (`docker compose version`).
- A web browser.

## Run on Windows (PowerShell)

Open this folder in VS Code, then open Terminal > New Terminal. Confirm the terminal is in the project root (the folder containing `docker-compose.yml`).

```powershell
docker --version
docker compose version
docker compose up --build -d
docker compose ps
```

Open these URLs:

- Demo API: http://localhost:5000
- API health: http://localhost:5000/health
- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000 (username `admin`, password `admin123`)

In Grafana, open **Dashboards** → **Cloud Monitoring Demo**. The Prometheus data source and dashboard are provisioned automatically.

## Generate sample traffic

Open a second PowerShell terminal and run:

```powershell
1..30 | ForEach-Object { Invoke-WebRequest http://localhost:5000/work | Out-Null }
```

Refresh the Grafana dashboard. Metrics can take a few seconds to appear.

## Verify metrics

Open http://localhost:5000/metrics and look for metrics beginning with `demo_`.

In Prometheus, open **Status → Targets** or visit http://localhost:9090/targets. The `demo-api` and `node-exporter` targets should show as UP.

## Test an incident (API unavailable)

Stop the API:

```powershell
docker compose stop demo-api
```

After the configured 15-second alert window, Prometheus should show `DemoApiTargetDown` as firing at http://localhost:9090/alerts.

Recover it:

```powershell
docker compose start demo-api
```

This demonstrates detection of an unavailable service. Prometheus evaluates the alert; this starter project does not send email/SMS notifications.

## Useful Docker commands

```powershell
docker compose logs -f
docker compose logs -f prometheus
docker compose logs -f grafana
docker compose restart
docker compose down
```

To remove containers and the named data volumes (this deletes stored Prometheus/Grafana data):

```powershell
docker compose down -v
```

## Troubleshooting

- **Docker daemon error:** Start Docker Desktop and wait until its engine is running.
- **Port already in use:** Stop the application using port 3000, 5000, 9090, or 9100, or change the host-side port mapping in `docker-compose.yml`.
- **Dashboard has no data:** Check `docker compose ps`, then `docker compose logs prometheus`; verify targets at `/targets`.
- **Grafana login:** Use the starter credentials above. Change them before exposing this service beyond your own machine.
- **Windows host metrics:** Node Exporter in this Compose file may report container/VM metrics rather than every Windows host metric. This is expected in a Docker Desktop environment.

## Project structure

```text
cloud-monitoring-devops-project/
├── app/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
├── prometheus/
│   ├── prometheus.yml
│   └── alert.rules.yml
├── grafana/
│   ├── provisioning/
│   │   ├── datasources/prometheus.yml
│   │   └── dashboards/dashboard.yml
│   └── dashboards/cloud-monitoring.json
├── docker-compose.yml
└── README.md
```

## What to explain in an interview

1. Why Docker Compose is useful for running multiple services together.
2. How Prometheus scrapes metrics from an HTTP metrics endpoint.
3. Why Grafana uses Prometheus as a data source.
4. What Node Exporter exposes and why it is used.
5. How the `up` metric helps detect a scrape target that is unavailable.
6. How you tested an incident by stopping and restarting the API.

## Important

This is a local learning and portfolio project, not a production-hardened monitoring stack. The Grafana credentials are demo credentials. Do not expose the services publicly with these settings.
