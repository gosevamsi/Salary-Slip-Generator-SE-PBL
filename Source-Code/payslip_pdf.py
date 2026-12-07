"""PDF salary slip generation using ReportLab (SRS section 4.3)."""
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer


def generate_payslip(path: str, emp: dict, month_year: str, pay: dict,
                     basic: float, hra: float, allowances: float,
                     company: str = "Company Name") -> str:
    styles = getSampleStyleSheet()
    doc = SimpleDocTemplate(path, pagesize=A4)
    grid = TableStyle([("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                       ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey)])

    info = Table([
        [f"Employee ID: {emp['id']}", f"Name: {emp['name']}"],
        [f"Department: {emp['department']}", f"Designation: {emp['designation']}"],
    ], colWidths=[250, 250])
    info.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.5, colors.grey)]))

    rows = [
        ["Earnings", "Amount", "Deductions", "Amount"],
        ["Basic Pay", f"{basic:,.0f}", "Provident Fund", f"{pay['pf']:,.0f}"],
        ["HRA", f"{hra:,.0f}", "Professional Tax", f"{pay['professional_tax']:,.0f}"],
        ["Allowances", f"{allowances:,.0f}", "TDS", f"{pay['tds']:,.0f}"],
        ["Gross Salary", f"{pay['gross_salary']:,.0f}", "Total Deductions", f"{pay['total_deductions']:,.0f}"],
        ["Net Salary", f"{pay['net_salary']:,.0f}", "", ""],
    ]
    table = Table(rows, colWidths=[125] * 4)
    table.setStyle(grid)

    doc.build([Paragraph(company, styles["Title"]),
               Paragraph(f"Pay Slip: {month_year}", styles["Heading2"]),
               info, Spacer(1, 16), table])
    return path
