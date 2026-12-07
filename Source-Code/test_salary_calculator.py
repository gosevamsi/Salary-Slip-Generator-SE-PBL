import pytest
from salary_calculator import SalaryStructure, calculate_salary


def test_sample_slip_from_srs():
    # SRS 4.3: Gross 48,000, deductions 5,300, net 42,700
    r = calculate_salary(SalaryStructure(30000, 12000, 6000), working_days=30, tds=1500)
    assert r["gross_salary"] == 48000
    assert r["total_deductions"] == 5300
    assert r["net_salary"] == 42700


def test_loss_of_pay():
    r = calculate_salary(SalaryStructure(30000, 12000, 6000), working_days=30, days_absent=3)
    assert r["loss_of_pay"] == 4800  # 48000 / 30 * 3


def test_invalid_working_days():
    with pytest.raises(ValueError):
        calculate_salary(SalaryStructure(30000, 12000, 6000), working_days=0)
