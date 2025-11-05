from openapi_spec_validator import validate_spec
import yaml

class SpecValidator:
    def __init__(self, spec_path):
        self.spec_path = spec_path

    def validate(self):
        with open(self.spec_path, "r") as f:
            spec = yaml.safe_load(f)

        errors = []
        try:
            validate_spec(spec)
        except Exception as e:
            errors.append(str(e))
        return errors