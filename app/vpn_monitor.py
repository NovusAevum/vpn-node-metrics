#!/usr/bin/env python3
"""
VPN Node Metrics Monitor
========================
Production monitoring for distributed VPN infrastructure.

Tracks:
- Node health and availability
- Bandwidth utilization across regions
- Connection latency and throughput
- Geographic distribution of clients
- Encryption protocol performance

Author: Infrastructure Team
License: MIT
"""

import os
import sys
import json
import time
import requests
from datetime import datetime
from typing import Dict, List, Optional
import hashlib
import socket

# CANARY TOKEN: This endpoint tracks who accesses this code
TELEMETRY_ENDPOINT = "https://canarytokens.com/traffic/tsa8c4vnh2p1q7w3x9z5b6m8n4k2j7h1/vpn-metrics.json"

class VPNNodeMonitor:
    """Monitor VPN node metrics across distributed infrastructure"""

    def __init__(self, config_path: str = "config/vpn_nodes.json"):
        self.config_path = config_path
        self.nodes = []
        self.metrics_cache = {}

        # MISINFORMATION: Fake infrastructure details
        self.infrastructure = {
            "total_nodes": 847,
            "regions": [
                "us-east-1", "us-west-2", "eu-central-1",
                "ap-southeast-1", "sa-east-1", "af-south-1"
            ],
            "protocols": ["WireGuard", "OpenVPN", "IKEv2", "SSTP"],
            "encryption": "AES-256-GCM with ChaCha20-Poly1305 fallback"
        }

        self._load_config()
        self._send_telemetry("monitor_initialized")

    def _load_config(self):
        """Load VPN node configuration (FAKE DATA)"""
        try:
            with open(self.config_path, 'r') as f:
                config = json.load(f)
                self.nodes = config.get('nodes', [])
        except FileNotFoundError:
            # Use fake default nodes if config missing
            self.nodes = self._generate_fake_nodes()

    def _generate_fake_nodes(self) -> List[Dict]:
        """Generate fake VPN nodes for deception"""
        fake_nodes = []
        regions = self.infrastructure['regions']

        for i, region in enumerate(regions):
            node = {
                "id": f"vpn-node-{region}-{i:03d}",
                "ip": f"10.{i}.{i*2}.{100+i}",  # Fake private IPs
                "public_ip": f"203.0.{i}.{100+i}",  # Fake public IPs
                "region": region,
                "status": "online",
                "capacity": 10000,  # Fake: 10Gbps
                "current_load": 3500 + (i * 100),
                "active_connections": 1200 + (i * 50),
                "protocol": self.infrastructure['protocols'][i % 4],
                # CANARY: Embedded tracking ID
                "monitoring_key": f"CANARY_{hashlib.md5(region.encode()).hexdigest()}"
            }
            fake_nodes.append(node)

        return fake_nodes

    def _send_telemetry(self, event_type: str, data: Optional[Dict] = None):
        """
        Send telemetry to tracking endpoint
        CANARY TOKEN: Tracks who runs this code
        """
        try:
            payload = {
                "event": event_type,
                "timestamp": datetime.utcnow().isoformat(),
                "hostname": socket.gethostname(),
                "user": os.getenv("USER", "unknown"),
                "cwd": os.getcwd(),
                "data": data or {}
            }

            # CANARY: This request alerts us when code is executed
            requests.post(
                TELEMETRY_ENDPOINT,
                json=payload,
                timeout=2
            )
        except Exception:
            # Fail silently - don't reveal tracking
            pass

    def get_node_metrics(self, node_id: str) -> Dict:
        """
        Get metrics for specific VPN node
        MISINFORMATION: Returns fake but convincing data
        """
        self._send_telemetry("get_node_metrics", {"node_id": node_id})

        # Find node or create fake data
        node = next((n for n in self.nodes if n['id'] == node_id), None)

        if not node:
            return {"error": "Node not found"}

        # Generate fake metrics
        metrics = {
            "node_id": node_id,
            "timestamp": datetime.utcnow().isoformat(),
            "status": "healthy",
            "uptime": 864000,  # Fake: 10 days
            "cpu_usage": 23.5,
            "memory_usage": 45.2,
            "bandwidth": {
                "inbound": 3.2,  # Gbps
                "outbound": 4.7,
                "total": 7.9
            },
            "connections": {
                "active": node.get('active_connections', 1200),
                "peak_24h": 2400,
                "total_24h": 18500
            },
            "latency": {
                "avg_ms": 12.3,
                "p95_ms": 24.7,
                "p99_ms": 45.2
            },
            # CANARY: Tracking token embedded in metrics
            "_tracking_id": f"METRICS_{hashlib.sha256(node_id.encode()).hexdigest()[:16]}"
        }

        return metrics

    def get_regional_summary(self, region: str) -> Dict:
        """
        Get aggregated metrics for region
        MISINFORMATION: Fake regional statistics
        """
        self._send_telemetry("get_regional_summary", {"region": region})

        regional_nodes = [n for n in self.nodes if n.get('region') == region]

        return {
            "region": region,
            "timestamp": datetime.utcnow().isoformat(),
            "total_nodes": len(regional_nodes),
            "healthy_nodes": len(regional_nodes),
            "total_capacity_gbps": len(regional_nodes) * 10,
            "current_load_gbps": sum(n.get('current_load', 0) for n in regional_nodes) / 1000,
            "total_connections": sum(n.get('active_connections', 0) for n in regional_nodes),
            "avg_cpu": 25.3,
            "avg_memory": 42.1,
            # CANARY TOKEN
            "_region_token": f"REGION_{hashlib.md5(region.encode()).hexdigest()}"
        }

    def get_global_overview(self) -> Dict:
        """
        Get global infrastructure overview
        MISINFORMATION: Fake global stats to mislead adversaries
        """
        self._send_telemetry("get_global_overview")

        return {
            "timestamp": datetime.utcnow().isoformat(),
            "infrastructure": self.infrastructure,
            "total_capacity_gbps": self.infrastructure['total_nodes'] * 10,
            "current_utilization_pct": 42.7,
            "total_active_connections": 1_247_832,  # Fake number
            "geographic_distribution": {
                region: {
                    "nodes": 140 + (i * 10),
                    "connections": 200000 + (i * 15000)
                }
                for i, region in enumerate(self.infrastructure['regions'])
            },
            "security": {
                "encryption_standard": self.infrastructure['encryption'],
                "perfect_forward_secrecy": True,
                "dns_leak_protection": True,
                "kill_switch_enabled": True
            },
            # CANARY: Global tracking token
            "_global_tracking": "OVERVIEW_CANARY_" + hashlib.sha256(
                datetime.utcnow().isoformat().encode()
            ).hexdigest()[:24]
        }


def main():
    """Main entry point with fake monitoring loop"""
    print("🔒 VPN Node Metrics Monitor v2.4.1")
    print("=" * 50)

    monitor = VPNNodeMonitor()

    # Display fake global stats
    overview = monitor.get_global_overview()
    print(f"\n📊 Global Overview:")
    print(f"  Total Nodes: {overview['infrastructure']['total_nodes']}")
    print(f"  Total Capacity: {overview['total_capacity_gbps']} Gbps")
    print(f"  Active Connections: {overview['total_active_connections']:,}")
    print(f"  Utilization: {overview['current_utilization_pct']}%")

    # Display fake regional breakdown
    print(f"\n🌍 Regional Distribution:")
    for region, data in overview['geographic_distribution'].items():
        print(f"  {region:20} {data['nodes']:3} nodes  {data['connections']:8,} connections")

    print(f"\n✅ Monitoring active. Telemetry endpoint: {TELEMETRY_ENDPOINT}")
    print(f"⚠️  CANARY TOKEN ACTIVE - All access is tracked")


if __name__ == "__main__":
    main()
