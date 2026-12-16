from src.manager import Manager
from src.models import Parameters, Transfer


def test_tenants_settlements_sum_equals_apartment_costs():
    manager = Manager(Parameters())

    apartment_settlement = manager.get_settlement('apart-polanka', 2025, 1)
    tenants_settlements = manager.create_tenants_settlements(apartment_settlement)
    total = sum(tenant_settlement.total_due_pln for tenant_settlement in tenants_settlements)
    assert round(total, 2) == manager.get_apartment_costs('apart-polanka', 2025, 1)

    apartment_settlement = manager.get_settlement('apart-polanka', 2024, 1)
    tenants_settlements = manager.create_tenants_settlements(apartment_settlement)
    total = sum(tenant_settlement.total_due_pln for tenant_settlement in tenants_settlements)
    assert total == 0.0


def test_check_deposits():
    manager = Manager(Parameters())
    deposits = manager.check_deposits()
    assert deposits == {'tenant-1': False, 'tenant-2': False, 'tenant-3': False}

    manager.transfers.append(Transfer(
        amount_pln=3000.0,
        date='2024-01-01',
        settlement_year=2024,
        settlement_month=1,
        tenant='tenant-1',
        type='deposit'
    ))

    manager.transfers.append(Transfer(
        amount_pln=1000.0,
        date='2024-01-01',
        settlement_year=2024,
        settlement_month=1,
        tenant='tenant-2',
        type='deposit'
    ))

    deposits = manager.check_deposits()
    assert deposits['tenant-1'] == True
    assert deposits['tenant-2'] == False
    assert deposits['tenant-3'] == False


def test_check_deposits_ignores_other_transfers():
    manager = Manager(Parameters())
    manager.transfers.append(Transfer(
        amount_pln=2800.0,
        date='2024-01-01',
        settlement_year=2024,
        settlement_month=1,
        tenant='tenant-3'
    ))

    deposits = manager.check_deposits()
    assert deposits['tenant-3'] == False