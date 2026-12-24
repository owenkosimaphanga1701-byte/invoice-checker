## Invoice summary
- **Supplier:** Mountain Fold Roasters
- **Invoice number:** INV-MF-0882
- **Date:** 11 January 2027
- **PO number:** PO-2004
- **Total:** R7,745.00
- **Last checked:** 24 December 2026 (re-checked, findings unchanged)

## Problems found
1. **Total does not add up.** Invoiced R7,745.00, expected R7,475.00.
   - 6,500.00 + 975.00 = R7,475.00
   - **Overcharge: 7,745.00 − 7,475.00 = R270.00**

**Working**

| Item | Qty (invoice / PO) | Unit price (invoice / PO) | Line total |
|---|---|---|---|
| Single Origin Ethiopia Beans 1kg | 10 / 10 | R365.00 / R365.00 | 10 × 365.00 = R3,650.00 ✓ |
| Espresso Blend Beans 1kg | 10 / 10 | R285.00 / R285.00 | 10 × 285.00 = R2,850.00 ✓ |

- Subtotal: 3,650.00 + 2,850.00 = R6,500.00 ✓
- VAT: 6,500.00 × 15% = R975.00 ✓
- Total: 6,500.00 + 975.00 = R7,475.00 ✗ (invoice says R7,745.00)

**Notes for the reviewer**
- The 4 and 7 may simply have been swapped when the total was typed, but the supplier should confirm.
- The invoice date is later than the date of this check (24 December 2026). Confirm the date before paying.

## Decision
Query with supplier

## Draft supplier email
**To:** accounts@mountainfoldroasters.example
**Subject:** Query on invoice INV-MF-0882 (PO-2004)

Hello,

Thank you for invoice INV-MF-0882, dated 11 January 2027.

The items and prices match our purchase order PO-2004, but the total does not add up. The subtotal of R6,500.00 plus VAT of R975.00 comes to R7,475.00, while the invoice shows a total due of R7,745.00, which is R270.00 more.

Could you please send a corrected invoice for R7,475.00, or explain the difference? We will hold payment until this is resolved.

Kind regards,
Kettle and Kiln Cafés
