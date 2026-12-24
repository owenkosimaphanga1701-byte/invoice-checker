## Invoice summary
- **Supplier:** Blue Kraal Dairy
- **Invoice number:** BKD-30412
- **Date:** 7 January 2027
- **PO number:** PO-2002
- **Total:** R3,539.70
- **Last checked:** 24 December 2026 (re-checked, findings unchanged)

## Problems found
1. **Wrong unit price: Full Cream Milk 2L.** Invoiced at R34.90, expected R32.50 (PO-2002).
   - Per unit: 34.90 − 32.50 = R2.40 too much
   - On 60 units: 60 × 2.40 = R144.00
   - VAT on that: 144.00 × 15% = R21.60
   - **Overcharge including VAT: R165.60**

**Working**

| Item | Qty (invoice / PO) | Unit price (invoice / PO) | Line total |
|---|---|---|---|
| Full Cream Milk 2L | 60 / 60 | R34.90 / **R32.50** ✗ | 60 × 34.90 = R2,094.00 (expected 60 × 32.50 = R1,950.00) |
| Oat Milk 1L | 24 / 24 | R41.00 / R41.00 | 24 × 41.00 = R984.00 ✓ |

| | Invoice (adds up correctly) | Expected at PO prices |
|---|---|---|
| Subtotal | 2,094.00 + 984.00 = R3,078.00 | 1,950.00 + 984.00 = R2,934.00 |
| VAT 15% | R461.70 | R440.10 |
| Total | R3,539.70 | R3,374.10 |

Difference: 3,539.70 − 3,374.10 = R165.60

**Notes for the reviewer**
- VAT was checked at 15% on every line, as the routine requires. Fresh milk is normally zero-rated for VAT in South Africa, so 15% on the Full Cream Milk may be wrong. Check this with your accountant. It is not included in the overcharge above or in the email.
- The invoice date is later than the date of this check (24 December 2026). Confirm the date before paying.

## Decision
Query with supplier

## Draft supplier email
**To:** billing@bluekraaldairy.example
**Subject:** Query on invoice BKD-30412 (PO-2002)

Hello,

Thank you for invoice BKD-30412, dated 7 January 2027.

The Full Cream Milk 2L is charged at R34.90 per unit, but our purchase order PO-2002 has it at R32.50. On 60 units, that is a difference of R144.00, or R165.60 including VAT.

Could you please send a corrected invoice for R3,374.10, or let us know the reason for the price change? We will hold payment until this is resolved.

Kind regards,
Kettle and Kiln Cafés
