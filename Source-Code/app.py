"""Salary Slip Generator - REST API (Flask + JWT role-based access).

Demo version: uses in-memory data. Replace USERS / EMPLOYEES with
PostgreSQL / MySQL tables (see SRS section 3.3) for production.
"""
import datetime
import os
from functools import wraps

import jwt
from flask import Flask, jsonify, request, send_file

from salary_calculator import SalaryStructure, calculate_salary
from payslip_pdf import generate_payslip

app = Flask(__name__)
SECRET = os.environ.get("JWT_SECRET", "change-me")

# Demo data (use hashed passwords + a real database in production)
USERS = {
    "admin":    {"password": "admin123", "role": "admin",      "emp_id": None},
    "hr":       {"password": "hr123",    "role": "hr",         "emp_id": None},
    "acc":      {"password": "acc123",   "role": "accountant", "emp_id": None},
    "emp001":   {"password": "emp123",   "role": "employee",   "emp_id": "EMP001"},
}
EMPLOYEES = {
    "EMP001": {"id": "EMP001", "name": "John Doe", "department": "Finance",
               "designation": "Accountant",
               "structure": {"basic": 30000, "hra": 12000, "allowances": 6000}},
}
PAYROLL = {}  # key: (emp_id, "YYYY-MM") -> payroll dict


def auth(*roles):
    def deco(fn):
        @wraps(fn)
        def wrapper(*a, **kw):
            token = request.headers.get("Authorization", "").replace("Bearer ", "")
            try:
                user = jwt.decode(token, SECRET, algorithms=["HS256"])
            except jwt.PyJWTError:
                return jsonify(error="Invalid or missing token"), 401
            if roles and user["role"] not in roles:
                return jsonify(error="Access denied"), 403
            request.user = user
            return fn(*a, **kw)
        return wrapper
    return deco


@app.post("/api/auth/login")
def login():
    d = request.get_json(force=True)
    u = USERS.get(d.get("username"))
    if not u or u["password"] != d.get("password"):
        return jsonify(error="Invalid credentials"), 401
    token = jwt.encode({"sub": d["username"], "role": u["role"], "emp_id": u["emp_id"],
                        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=2)},
                       SECRET, algorithm="HS256")
    return jsonify(token=token, role=u["role"])


@app.get("/api/employees")
@auth("admin", "hr", "accountant")
def list_employees():
    return jsonify(list(EMPLOYEES.values()))


@app.post("/api/employees")
@auth("admin", "hr")
def add_employee():
    d = request.get_json(force=True)
    EMPLOYEES[d["id"]] = d
    return jsonify(d), 201


@app.post("/api/payroll/calculate")
@auth("accountant")
def calculate():
    d = request.get_json(force=True)
    emp = EMPLOYEES.get(d["emp_id"])
    if not emp:
        return jsonify(error="Employee not found"), 404
    try:
        result = calculate_salary(SalaryStructure(**emp["structure"]),
                                  working_days=d["working_days"],
                                  days_absent=d.get("days_absent", 0),
                                  tds=d.get("tds", 0), bonus=d.get("bonus", 0),
                                  overtime=d.get("overtime", 0))
    except ValueError as e:
        return jsonify(error=str(e)), 400
    PAYROLL[(d["emp_id"], d["month"])] = result
    return jsonify(result)


@app.get("/api/slips/<emp_id>/<month>")
@auth("accountant", "admin", "employee")
def get_slip(emp_id, month):
    user = request.user
    if user["role"] == "employee" and user["emp_id"] != emp_id:
        return jsonify(error="Access denied"), 403  # TC10
    pay = PAYROLL.get((emp_id, month))
    if not pay:
        return jsonify(error="Payroll not calculated"), 404
    emp, s = EMPLOYEES[emp_id], EMPLOYEES[emp_id]["structure"]
    path = f"/tmp/{emp_id}_{month}.pdf"
    generate_payslip(path, emp, month, pay, s["basic"], s["hra"], s["allowances"])
    return send_file(path, mimetype="application/pdf", as_attachment=True)


if __name__ == "__main__":
    app.run(debug=True)
