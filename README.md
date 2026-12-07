# Salary Slip Generator
**Live Demo:** https://smart-payslip-portal.lovable.app

**Software Engineering – Project-Based Learning (PBL)**
A cloud-based payroll and payslip automation system that calculates salaries and produces downloadable PDF salary slips, with role-based access.

## Team Members

| Roll Number | Name |
|---|---|
| 2025DCSBT10358 | G Vamsi (Team Leader) |
| 2025DCSBT10359 | G Govardhan Reddy |
| 2025DCSBT10360 | G Farjana Shaik |
| 2025DCSBT10361 | G Geethika Uma Mythri |
| 2025DCSBT10362 | G Deepika |

## Problem Statement
Manual payroll relies on spreadsheets and hand-made payslips, which causes calculation errors, delays, inconsistent formats, lost records and a risk of unauthorized access to salary data. This project provides an automated, secure, role-based alternative.

## Key Features
- Employee and salary-structure management
- Attendance, leave and overtime tracking
- Automatic calculation of gross, deductions (PF, ESI, professional tax, TDS, loss-of-pay) and net pay
- PDF salary slip generation (single and bulk)
- Email delivery and employee self-service portal
- Payroll reports (Excel / PDF)
- JWT authentication with role-based access (Admin, HR Manager, Accountant, Employee)

## Salary Formulas
```
Gross Salary     = Basic + HRA + Allowances + Bonus + Overtime
Loss-of-Pay      = (Gross / Working Days) x Days Absent
Total Deductions = PF + ESI + Professional Tax + TDS + LOP + Other
Net Salary       = Gross - Total Deductions
```

## Tech Stack
| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript / React |
| Backend | Python (Flask / Django) REST API |
| Database | MySQL / PostgreSQL |
| PDF Generation | ReportLab |
| Authentication | JWT + Role-Based Access Control |
| Cloud | AWS / Azure / Google Cloud |
| Version Control | Git / GitHub |

## Repository Structure
```
.
├── Documentation/
│   └── Salary_Slip_Generator_SRS.docx        Project report (SRS)
├── Presentation/
│   └── Salary_Slip_Generator_Presentation.pptx   Project PPT
├── Source-Code/
│   ├── salary_calculator.py                  Salary calculation logic
│   ├── payslip_pdf.py                        PDF salary slip generator
│   ├── app.py                                Flask REST API (JWT + roles)
│   ├── test_salary_calculator.py             Unit tests
│   └── requirements.txt
├── APIs/
│   └── API_Documentation.md                  Endpoint reference
└── README.md
```

## How to Run the Code Snippets
```bash
cd Source-Code
pip install -r requirements.txt
pytest                 # run unit tests
python app.py          # start API at http://127.0.0.1:5000
```
Demo logins (in-memory test data only): `admin/admin123`, `hr/hr123`, `acc/acc123`, `emp001/emp123`.

## Notes
- The code snippets are a working demonstration of the core modules (calculation, PDF slip, secured API). A full system would replace the in-memory data with a database.
- AI tools were used to assist in generating code snippets and API design.
