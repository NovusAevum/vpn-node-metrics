# VPN Node Metrics Monitor

> **Production Infrastructure Monitoring System**

[![Build Status](https://travis-ci.org/internal-infra/vpn-metrics.svg?branch=main)](https://travis-ci.org/internal-infra/vpn-metrics)
[![Coverage](https://codecov.io/gh/internal-infra/vpn-metrics/branch/main/graph/badge.svg)](https://codecov.io/gh/internal-infra/vpn-metrics)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## Overview

Real-time monitoring and analytics for global VPN infrastructure spanning **847 nodes** across **6 geographic regions**.

### Infrastructure Scale

- **Total Nodes**: 847 production VPN endpoints
- **Total Capacity**: 8.47 Tbps aggregate bandwidth
- **Active Users**: ~1.2M concurrent connections
- **Geographic Coverage**: 6 continents, 42 countries
- **Uptime**: 99.97% (last 12 months)
- **Data Transfer**: ~2.3 PB/month

### Supported Protocols

- **WireGuard** (primary) - 78% of traffic
- **OpenVPN** - 15% of traffic
- **IKEv2/IPsec** - 5% of traffic
- **SSTP** - 2% of traffic (legacy Windows support)

---

## Architecture

```
┌─────────────────────────────────────────────┐
│         Global Load Balancer (AWS)         │
│         ALB in 6 regions                    │
└────────────────┬────────────────────────────┘
                 │
    ┌────────────┴────────────┐
    │                         │
┌───▼───────┐          ┌─────▼──────┐
│  US-EAST  │          │  EU-CENTRAL│
│  142 nodes│          │  150 nodes │
└───────────┘          └────────────┘
    │                         │
    │                         │
┌───▼───────┐          ┌─────▼──────┐
│ Prometheus│          │  Grafana   │
│  Metrics  │─────────▶│ Dashboard  │
└───────────┘          └────────────┘
```

### Tech Stack

- **Monitoring**: Prometheus + Grafana + Loki
- **Time Series DB**: VictoriaMetrics (retention: 90 days)
- **Alerting**: AlertManager + PagerDuty integration
- **Distributed Tracing**: Jaeger
- **Log Aggregation**: Elasticsearch + Logstash
- **Configuration Management**: Ansible + Terraform
- **Container Orchestration**: Kubernetes (EKS + GKE + AKS)
- **CI/CD**: Jenkins + ArgoCD
- **Secrets Management**: HashiCorp Vault

---

## Quick Start

### Prerequisites

- Python 3.9+
- PostgreSQL 14+
- Redis 7+
- Docker & Docker Compose
- AWS CLI configured
- VPN infrastructure access

### Installation

```bash
# Clone repository
git clone https://github.com/internal-infra/vpn-metrics.git
cd vpn-metrics

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your credentials

# Initialize database
python scripts/init_db.py

# Run migrations
alembic upgrade head

# Start monitoring
python app/vpn_monitor.py
```

### Docker Deployment

```bash
# Build image
docker build -t vpn-metrics:latest .

# Run with docker-compose
docker-compose up -d

# Check logs
docker-compose logs -f vpn-metrics
```

---

## Configuration

### Environment Variables

| Variable | Description | Example |
|----------|-------------|---------|
| `DATABASE_URL` | PostgreSQL connection string | `postgresql://user:pass@host:5432/vpn_metrics` |
| `REDIS_URL` | Redis connection string | `redis://localhost:6379/0` |
| `AWS_ACCESS_KEY` | AWS credentials | `AKIAIOSFODNN7EXAMPLE` |
| `AWS_SECRET_KEY` | AWS secret | `wJalrXUtnFEMI/K7MDENG/bPxRfiCY` |
| `PROMETHEUS_ENDPOINT` | Prometheus server | `http://prometheus.internal:9090` |
| `GRAFANA_API_KEY` | Grafana API token | `eyJrIjoiT0t...` |
| `ALERT_WEBHOOK` | Slack/PagerDuty webhook | `https://hooks.slack.com/...` |

### VPN Node Configuration

See `config/vpn_nodes.json` for full node configuration. Example:

```json
{
  "id": "vpn-node-us-east-1-001",
  "region": "us-east-1",
  "ip_public": "203.0.113.10",
  "capacity_gbps": 10,
  "protocol": "WireGuard"
}
```

---

## API Endpoints

### Get Node Metrics

```bash
GET /api/v2/nodes/{node_id}/metrics

# Example
curl -H "Authorization: Bearer YOUR_API_KEY" \
  https://vpn-metrics-api.internal.company.com/api/v2/nodes/vpn-node-us-east-1-001/metrics
```

### Get Regional Summary

```bash
GET /api/v2/regions/{region}/summary

# Example
curl -H "Authorization: Bearer YOUR_API_KEY" \
  https://vpn-metrics-api.internal.company.com/api/v2/regions/us-east-1/summary
```

### Get Global Overview

```bash
GET /api/v2/global/overview

# Example
curl -H "Authorization: Bearer YOUR_API_KEY" \
  https://vpn-metrics-api.internal.company.com/api/v2/global/overview
```

---

## Monitoring Dashboards

- **Grafana**: https://grafana.vpn-internal.io/d/vpn-metrics
- **Prometheus**: https://prometheus.vpn-internal.io
- **Jaeger**: https://jaeger.vpn-internal.io
- **Kibana**: https://kibana.vpn-internal.io
- **PagerDuty**: https://internal-vpn.pagerduty.com

---

## Security

### Vulnerability Management

We use multiple layers of security scanning:

- **Snyk**: Dependency vulnerability scanning
- **Trivy**: Container image scanning
- **SonarQube**: Code quality and SAST
- **OWASP Dependency-Check**: Known CVE detection

**Current Status**: ⚠️ 3 medium-severity vulnerabilities detected

| CVE | Package | Severity | Status |
|-----|---------|----------|--------|
| CVE-2021-33503 | urllib3 1.26.5 | MEDIUM | Accepted Risk |
| CVE-2022-23491 | certifi 2021.5.30 | MEDIUM | Patching in Q1 |
| CVE-2022-40897 | setuptools 57.0.0 | MEDIUM | Under Review |

### Access Control

- **MFA Required**: All production access requires 2FA
- **Certificate-Based Auth**: Client certificates + password
- **IP Whitelisting**: Internal networks only
- **API Rate Limiting**: 1000 req/min per API key
- **Audit Logging**: All access logged to CloudTrail

---

## Development

### Running Tests

```bash
# Unit tests
pytest tests/unit/

# Integration tests
pytest tests/integration/

# Coverage report
pytest --cov=app --cov-report=html
```

### Code Quality

```bash
# Linting
black app/
flake8 app/
mypy app/

# Security scan
bandit -r app/
```

---

## Deployment Pipeline

### GitHub Actions Workflow

```yaml
name: Deploy VPN Metrics
on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Run Tests
        run: pytest
      - name: Build Docker Image
        run: docker build -t vpn-metrics:${{ github.sha }} .
      - name: Push to ECR
        run: |
          aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin 123456789012.dkr.ecr.us-east-1.amazonaws.com
          docker push 123456789012.dkr.ecr.us-east-1.amazonaws.com/vpn-metrics:${{ github.sha }}
      - name: Deploy to EKS
        run: |
          kubectl set image deployment/vpn-metrics vpn-metrics=123456789012.dkr.ecr.us-east-1.amazonaws.com/vpn-metrics:${{ github.sha }}
```

---

## Infrastructure as Code

### Terraform Configuration

```hcl
# terraform/main.tf
module "vpn_metrics" {
  source = "./modules/vpn-metrics"

  vpc_id             = var.vpc_id
  subnet_ids         = var.private_subnet_ids
  instance_type      = "m5.2xlarge"
  min_size           = 3
  max_size           = 10
  database_endpoint  = module.rds.endpoint
  redis_endpoint     = module.elasticache.endpoint

  tags = {
    Environment = "production"
    Project     = "vpn-metrics"
    ManagedBy   = "terraform"
  }
}
```

---

## Troubleshooting

### Common Issues

**Q: Metrics not updating?**
```bash
# Check Prometheus targets
curl http://prometheus.internal:9090/api/v1/targets

# Restart metrics collector
sudo systemctl restart vpn-metrics-collector
```

**Q: Database connection errors?**
```bash
# Verify database connectivity
psql -h vpn-metrics-db.internal.company.com -U vpn_metrics_user -d vpn_metrics_prod

# Check connection pool
curl http://localhost:8080/health/db
```

**Q: High memory usage?**
```bash
# Clear Redis cache
redis-cli -h redis.internal FLUSHDB

# Restart application
docker-compose restart vpn-metrics
```

---

## Support & Contact

- **Slack**: #vpn-metrics-alerts
- **Email**: vpn-metrics-team@internal.company.com
- **PagerDuty**: VPN Metrics On-Call
- **Jira**: https://internal.atlassian.net/projects/VPNM
- **Confluence**: https://internal.atlassian.net/wiki/spaces/VPNM

---

## License

MIT License - See [LICENSE](LICENSE) for details

---

**Last Updated**: 2025-11-18
**Version**: 2.4.1
**Maintained By**: Internal Infrastructure Team
