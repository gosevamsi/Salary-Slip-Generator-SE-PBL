"""Salary calculation module (SRS section 4.2).

Gross Salary     = Basic + HRA + Allowances + Bonus + Overtime
Loss-of-Pay      = (Gross / Working Days) * Days Absent
Total Deductions = PF + ESI + Professional Tax + TDS + LOP + Other
Net Salary       = Gross - Total Deductions
"""
from dataclasses import dataclass


@dataclass
class SalaryStructure:
    basic: float
    hra: float
    allowances: float
    pf_percent: float = 12.0   # % of basic
    esi_percent: float = 0.0   # % of gross (0 if not applicable)
    professional_tax: float = 200.0


def calculate_salary(s: SalaryStructure, working_days: int, days_absent: int = 0,
                     bonus: float = 0.0, overtime: float = 0.0,
                     tds: float = 0.0, other_deductions: float = 0.0) -> dict:
    if working_days <= 0:
        raise ValueError("working_days must be greater than 0")
    if not 0 <= days_absent <= working_days:
        raise ValueError("days_absent must be between 0 and working_days")

    gross = s.basic + s.hra + s.allowances + bonus + overtime
    pf = s.basic * s.pf_percent / 100
    esi = gross * s.esi_percent / 100
    lop = gross / working_days * days_absent
    total_deductions = pf + esi + s.professional_tax + tds + lop + other_deductions

    return {
        "gross_salary": round(gross, 2),
        "pf": round(pf, 2),
        "esi": round(esi, 2),
        "professional_tax": round(s.professional_tax, 2),
        "tds": round(tds, 2),
        "loss_of_pay": round(lop, 2),
        "other_deductions": round(other_deductions, 2),
        "total_deductions": round(total_deductions, 2),
        "net_salary": round(gross - total_deductions, 2),
    }
