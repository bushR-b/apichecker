import argparse
from scanner.orchestrator import ScannerOrchestrator


def main():
    parser = argparse.ArgumentParser(description="API Security & Contract Analyzer")
    parser.add_argument("--target", help="API base URL or path to OpenAPI file", required=True)
    parser.add_argument("--spec", help="OpenAPI spec file path", required=False)
    parser.add_argument("--report", help="Output report file (JSON or HTML)", default="report.json")
    parser.add_argument("--plugins", nargs="+", help="Plugins to run", default=["bola", "injection"])

    args = parser.parse_args()

    orchestrator = ScannerOrchestrator(
        target=args.target,
        spec_path=args.spec,
        plugins=args.plugins,
        report_path=args.report
    )

    orchestrator.run()

if __name__ == "__main__":
    main()