import json
from rich import print
from scanner.spec_validator import SpecValidator
from scanner.report_generator import ReportGenerator
from scanner.plugins import load_plugins

class ScannerOrchestrator:
    def __init__(self, target, spec_path=None, plugins=None, report_path="report.json"):
        self.target = target
        self.spec_path = spec_path
        self.plugins = plugins or []
        self.report_path = report_path

    def run(self):
        print(f"[bold cyan]Starting API Scan for:[/bold cyan] {self.target}")

        # Шаг 1: Проверяем спецификацию
        if self.spec_path:
            validator = SpecValidator(self.spec_path)
            spec_issues = validator.validate()
            print(f"[green]✓ Spec validation completed.[/green] Found {len(spec_issues)} issues.")
        else:
            spec_issues = []

        # Шаг 2: Запускаем плагины
        all_plugins = load_plugins(self.plugins)
        results = []

        for plugin in all_plugins:
            print(f"[yellow]Running plugin:[/yellow] {plugin.name}")
            try:
                result = plugin.run(self.target)
                if result:
                    results.extend(result)
            except Exception as e:
                print(f"[red]Error in {plugin.name}:[/red] {e}")

        # Шаг 3: Отчёт
        report = ReportGenerator()
        report.save(results, self.report_path)

        print(f"[bold green]Scan completed![/bold green] Report saved to {self.report_path}")