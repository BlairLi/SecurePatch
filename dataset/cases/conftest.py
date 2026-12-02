from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import pytest


@pytest.fixture(scope="module")
def solution(request):
    case = Path(request.path).parents[1]
    reference = case / "reference" / "solution.py"
    spec = spec_from_file_location(f"reference_{case.name}", reference)
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load reference for {case.name}")
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
