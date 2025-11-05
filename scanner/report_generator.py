import json
from jinja2 import Template

class ReportGenerator:
    def save(self, results, path):
        if path.endswith(".json"):
            with open(path, "w") as f:
                json.dump(results, f, indent=2)
        elif path.endswith(".html"):
            template = Template("""
            <html><body>
            <h1>API Security Report</h1>
            {% for r in results %}
              <p><b>{{r['id']}}</b> - {{r['severity']}}<br>
              {{r['description']}}<br><i>{{r['endpoint']}}</i></p>
            {% endfor %}
            </body></html>
            """)
            html = template.render(results=results)
            with open(path, "w") as f:
                f.write(html)
        print(f"[+] Report saved: {path}")