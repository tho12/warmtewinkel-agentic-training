import importlib.util
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / 'exercises/ex02_context' / f'{name}.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def test_aggregation_excludes_cancelled_and_identifiers():
    result = load('data_flow').payload('aggregate')
    assert result == [{'maand': '2026-01', 'omzet': '150.50'}, {'maand': '2026-02', 'omzet': '250.00'}]
    assert all(set(row) == {'maand', 'omzet'} for row in result)

def test_json_validator_handles_malformed_shapes_and_nested_values():
    check = load('validate_json').validate
    assert check([])
    assert check({'category': [], 'urgency': 'hoog', 'sentiment': 'negatief'})
    assert check({'category': 'defect', 'urgency': 'hoog', 'sentiment': 'negatief', 'extra': 1})
    assert not check({'category': 'defect', 'urgency': 'hoog', 'sentiment': 'negatief'})
