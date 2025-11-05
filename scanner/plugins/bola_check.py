import requests
from .base import PluginBase

class Plugin(PluginBase):
    name = "BOLA Check"
    description = "Detects Broken Object Level Authorization vulnerabilities."

    def run(self, target):
        issues = []
        endpoints = ["/users/{id}", "/orders/{id}"]  # пример
        for ep in endpoints:
            url1 = target + ep.replace("{id}", "1")
            url2 = target + ep.replace("{id}", "2")

            r1 = requests.get(url1, headers={"Authorization": "Bearer user1"})
            r2 = requests.get(url2, headers={"Authorization": "Bearer user2"})

            if r2.status_code == 200 and r2.text == r1.text:
                issues.append({
                    "id": "BOLA-001",
                    "severity": "High",
                    "endpoint": ep,
                    "description": "Data exposure between users detected"
                })
        return issues