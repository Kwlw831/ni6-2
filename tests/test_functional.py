import pytest
from src.manager import Manager
from src.models import Parameters


def test_total_costs():
    manager = Manager(Parameters())
    total_costs = manager.get_apartment_costs("apart-polanka", 2025, 1)
    assert total_costs is not None
    settlement = manager.get_settlement("apart-polanka", 2025, 1)
    assert settlement is not None
    tenants_settlements = manager.create_tenants_settlements(settlement)
    assert tenants_settlements is not None
    total = sum(tenant.total_due_pln for tenant in tenants_settlements)
    assert total == total_costs


def test_tax():
    manager = Manager(Parameters())
    with pytest.raises(ValueError):
        manager.get_tax(2025, 0, 0.085)
    with pytest.raises(ValueError):
        manager.get_tax(2025, 13, 0.085)
    assert manager.get_tax(2025, 1, 0.085) == 78
