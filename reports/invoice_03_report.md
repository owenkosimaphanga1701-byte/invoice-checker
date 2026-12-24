## Invoice summary
- **Supplier:** Greyrock Packaging
- **Invoice number:** GP-5583
- **Date:** 8 January 2027
- **PO number:** PO-2003
- **Total:** R6,054.75
- **Last checked:** 24 December 2026 (re-checked, findings unchanged)

## Problems found
1. **Item not ordered: Paper Napkins (pack of 100).** Invoiced R435.00 (15 × R29.00), expected R0.00. This item is not on PO-2003.
   - VAT on that: 435.00 × 15% = R65.25
   - **Overcharge including VAT: R500.25**

**Working**

| Item | Qty (invoice / PO) | Unit price (invoice / PO) | Line total |
|---|---|---|---|
| Takeaway Cups 250ml (pack of 50) | 40 / 40 | R68.00 / R68.00 | 40 × 68.00 = R2,720.00 ✓ |
| Cup Lids (pack of 50) | 40 / 40 | R39.00 / R39.00 | 40 × 39.00 = R1,560.00 ✓ |
| Paper Straws (pack of 100) | 10 / 10 | R55.00 / R55.00 | 10 × 55.00 = R550.00 ✓ |
| Paper Napkins (pack of 100) | 15 / **not on PO** ✗ | R29.00 / none | 15 × 29.00 = R435.00 (expected R0.00) |

| | Invoice (adds up correctly) | Expected from PO |
|---|---|---|
| Subtotal | 2,720.00 + 1,560.00 + 550.00 + 435.00 = R5,265.00 | 2,720.00 + 1,560.00 + 550.00 = R4,830.00 |
| VAT 15% | R789.75 | R724.50 |
| Total | R6,054.75 | R5,554.50 |

Difference: 6,054.75 − 5,554.50 = R500.25

**Notes for the reviewer**
- Check whether the napkins were delivered, and whether anyone ordered them outside the PO, before sending the email.
- The invoice date is later than the date of this check (24 December 2026). Confirm the date before paying.

## Decision
Query with supplier

## Draft supplier email
**To:** invoices@greyrockpackaging.example
**Subject:** Query on invoice GP-5583 (PO-2003)

Hello,

Thank you for invoice GP-5583, dated 8 January 2027.

The invoice includes 15 × Paper Napkins (pack of 100) at R29.00, a total of R435.00, or R500.25 including VAT. This item is not on our purchase order PO-2003.

Could you please send a corrected invoice for R5,554.50 without the napkins, or let us know who ordered them and when? We will hold payment until this is resolved.

Kind regards,
Kettle and Kiln Cafés
