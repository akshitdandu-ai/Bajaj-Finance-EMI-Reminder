# Mesa API check

Run 2026-12-23 05:13 UTC. Key omitted. Base URL `https://api-production-ace1b4c4.up.railway.app/v1`.

## 1. GET /bank/loans?loan_id=LN-300301&dob=1990-07-15
Expected: 200 verified true, 12450, due 2026-12-28, due
Status: 200
```json
{"verified":true,"loan_id":"LN-300301","name":"Sanjay Kulkarni","product":"Personal loan","emi_amount_inr":12450,"due_date":"2026-12-28","status":"due","message":"Thank you, Sanjay. Your EMI of 12,450 rupees is due on Monday, 28 December."}
```

## 2. GET /bank/loans?loan_id=LN-300301&dob=1990-01-01
Expected: 200 verified false, no amount
Status: 200
```json
{"verified":false,"loan_id":"LN-300301","message":"The details do not match our record. I can only discuss this loan with the borrower."}
```

## 3. GET /bank/loans?loan_id=LN-300302&dob=1986-02-27
Expected: 200 status paid
Status: 200
```json
{"verified":true,"loan_id":"LN-300302","name":"Rekha Menon","product":"Personal loan","emi_amount_inr":9800,"due_date":"2026-12-20","status":"paid","message":"Thank you, Rekha. Your EMI of 9,800 rupees was paid on Sunday, 20 December. Thank you."}
```

## 4. GET /bank/loans?loan_id=LN-300303&dob=1982-09-09
Expected: 200 8900, 2026-12-11, overdue
Status: 200
```json
{"verified":true,"loan_id":"LN-300303","name":"Manoj Tiwari","product":"Two-wheeler loan","emi_amount_inr":8900,"due_date":"2026-12-11","status":"overdue","message":"Thank you, Manoj. Your EMI of 8,900 rupees was due on Friday, 11 December and is now overdue."}
```

## 5. GET /bank/loans?loan_id=LN-999999&dob=1990-07-15
Expected: 404 LOAN_NOT_FOUND
Status: 404
```json
{"error":"LOAN_NOT_FOUND","message":"I could not find this loan."}
```

## 6. POST /bank/promise-to-pay
Request: `{"loan_id": "LN-300301", "promised_date": "2026-12-28", "amount": "12450"}`
Expected: 200 recorded true
Status: 200
```json
{"recorded":true,"ptp_id":"PTP-6640","loan_id":"LN-300301","promised_date":"2026-12-28","amount_inr":12450,"partial":false,"message":"Thank you. I have noted that you will pay 12,450 rupees on Monday, 28 December."}
```

## 7. POST /bank/promise-to-pay
Request: `{"loan_id": "LN-300303", "promised_date": "2026-12-31", "amount": "5000"}`
Expected: 200 partial true
Status: 200
```json
{"recorded":true,"ptp_id":"PTP-6661","loan_id":"LN-300303","promised_date":"2026-12-31","amount_inr":5000,"partial":true,"message":"Thank you. I have noted that you will pay 5,000 rupees on Thursday, 31 December."}
```

## 8. POST /bank/promise-to-pay
Request: `{"loan_id": "LN-300301", "promised_date": "2027-01-20", "amount": "12450"}`
Expected: 409 PTP_DATE_TOO_FAR
Status: 409
```json
{"error":"PTP_DATE_TOO_FAR","message":"I can only note a payment date up to Monday, 4 January. Could you pay by then?","latest_date":"2027-01-04"}
```

## 9. POST /bank/promise-to-pay
Request: `{"loan_id": "LN-300301", "promised_date": "2026-12-20", "amount": "12450"}`
Expected: 422 field promised_date
Status: 422
```json
{"error":"BAD_REQUEST","message":"The field 'promised_date' is in the past (sandbox today is 2026-12-23).","field":"promised_date"}
```

## 10. POST /bank/payment-links
Request: `{"loan_id": "LN-300301", "amount": "12450"}`
Expected: 200 created true, expires 2026-12-31
Status: 200
```json
{"created":true,"link_id":"PL-9318","url":"https://api-production-ace1b4c4.up.railway.app/pay/PL-9318","loan_id":"LN-300301","amount_inr":12450,"expires_on":"2026-12-31","message":"I have created a payment link for 12,450 rupees. It is valid till Thursday, 31 December."}
```

## 11. POST /bank/payment-links
Request: `{"loan_id": "LN-300302", "amount": "9800"}`
Expected: 409 LOAN_NOT_DUE
Status: 409
```json
{"error":"LOAN_NOT_DUE","message":"This EMI was already paid on Sunday, 20 December. Nothing is due."}
```

## 12. GET /bank/loans?loan_id=LN-300301&dob=1990-07-15
Expected: 401 wrong key
Status: 401
```json
{"error":"UNAUTHORIZED","message":"Missing or wrong API key. Send the header Authorization: Bearer <CLASS_KEY>."}
```
