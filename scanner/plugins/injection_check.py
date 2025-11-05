import requests
from .base import PluginBase

class Plugin(PluginBase):
    name = "SQL Injection Check"
    description = "Tests API for SQL Injection points."

    def run(self, target):
        payloads = ["' OR '1'='1", "' UNION SELECT null--", '" OR ""="']
        endpoints = ["/login", "/search?q=test"]
        issues = []

        for ep in endpoints:
            for p in payloads:
                url = target + ep.replace("test", p)
                resp = requests.get(url)
                if any(x in resp.text.lower() for x in ["sql", "syntax", "mysql", "sqlite"]):
                    issues.append({
                        "id": "SQLI-001",
                        "severity": "High",
                        "endpoint": ep,
                        "payload": p,
                        "description": "Potential SQL injection detected"
                    })
        return issues