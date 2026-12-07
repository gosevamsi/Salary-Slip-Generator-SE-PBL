# API Documentation – Salary Slip Generator

Base URL (local): `http://127.0.0.1:5000`
Authentication: JWT. Send `Authorization: Bearer <token>` on every request except login.

| Method | Endpoint | Roles allowed | Description |
|---|---|---|---|
| POST | `/api/auth/login` | Public | Log in and receive a JWT |
| GET | `/api/employees` | Admin, HR, Accountant | List employees |
| POST | `/api/employees` | Admin, HR | Add an employee |
| POST | `/api/payroll/calculate` | Accountant | Calculate salary for an employee and month |
| GET | `/api/slips/{emp_id}/{month}` | Accountant, Admin, Employee (own slip only) | Download PDF salary slip |

## POST /api/auth/login
Request:
```json
{ "username": "acc", "password": "acc123" }
```
Response `200`:
```json
{ "token": "<jwt>", "role": "accountant" }
```
Error `401`: `{ "error": "Invalid credentials" }`

## POST /api/employees
Request:
```json
{
  "id": "EMP002", "name": "Jane Roe", "department": "HR", "designation": "Executive",
  "structure": { "basic": 25000, "hra": 10000, "allowances": 5000 }
}
```
Response `201`: the created employee.

## POST /api/payroll/calculate
Request:
```json
{ "emp_id": "EMP001", "month": "2026-11", "working_days": 30, "days_absent": 0, "tds": 1500 }
```
Optional fields: `bonus`, `overtime`.

Response `200`:
```json
{
  "gross_salary": 48000, "pf": 3600.0, "esi": 0.0, "professional_tax": 200.0,
  "tds": 1500, "loss_of_pay": 0.0, "other_deductions": 0.0,
  "total_deductions": 5300.0, "net_salary": 42700.0
}
```
Errors: `404` employee not found, `400` invalid working/absent days.

## GET /api/slips/{emp_id}/{month}
Example: `GET /api/slips/EMP001/2026-11`
Response `200`: PDF file (`application/pdf`).
Errors: `401` missing/invalid token, `403` access denied (an employee requesting another employee's slip), `404` payroll not yet calculated.

## Example (curl)
```bash
TOKEN=$(curl -s -X POST localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"acc","password":"acc123"}' | python -c "import sys,json;print(json.load(sys.stdin)['token'])")

curl -X POST localhost:5000/api/payroll/calculate \
  -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"emp_id":"EMP001","month":"2026-11","working_days":30,"tds":1500}'
```
