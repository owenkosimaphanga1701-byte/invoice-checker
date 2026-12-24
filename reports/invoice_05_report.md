## Invoice summary
- **Supplier:** Mountain Fold Roasters
- **Invoice number:** INV-MF-0894
- **Date:** 13 January 2027
- **PO number:** PO-2001
- **Total:** R8,337.50
- **Last checked:** 24 December 2026 (re-checked, findings unchanged)

## Problems found
1. **Possible duplicate of invoice_01 (INV-MF-0871).** Invoiced R8,337.50, expected R0.00, because PO-2001 is already fully billed on INV-MF-0871.
   - **Amount at risk: R8,337.50 (the full invoice)**

| | invoice_01 | invoice_05 |
|---|---|---|
| Invoice number | INV-MF-0871 | INV-MF-0894 |
| Date | 6 January 2027 | 13 January 2027 |
| PO number | PO-2001 | PO-2001 |
| Espresso Blend Beans 1kg | 20 × R285.00 | 20 × R285.00 |
| Decaf Beans 1kg | 5 × R310.00 | 5 × R310.00 |
| Total | R8,337.50 | R8,337.50 |

**Working**

| Item | Qty (invoice / PO) | Unit price (invoice / PO) | Line total |
|---|---|---|---|
| Espresso Blend Beans 1kg | 20 / 20 | R285.00 / R285.00 | 20 × 285.00 = R5,700.00 ✓ |
| Decaf Beans 1kg | 5 / 5 | R310.00 / R310.00 | 5 × 310.00 = R1,550.00 ✓ |

- Subtotal: 5,700.00 + 1,550.00 = R7,250.00 ✓
- VAT: 7,250.00 × 15% = R1,087.50 ✓
- Total: 7,250.00 + 1,087.50 = R8,337.50 ✓

**Notes for the reviewer**
- Check whether a second delivery arrived. If so, it needs its own purchase order.
- The invoice date is later than the date of this check (24 December 2026). Confirm the date before paying.

## Decision
Query with supplier

## Draft supplier email
**To:** accounts@mountainfoldroasters.example
**Subject:** Possible duplicate invoice INV-MF-0894 (PO-2001)

Hello,

Thank you for invoice INV-MF-0894, dated 13 January 2027, for R8,337.50.

It appears to be a duplicate of invoice INV-MF-0871, dated 6 January 2027. Both have the same purchase order (PO-2001), items, quantities and total, and we placed only one order under PO-2001.

Could you please cancel INV-MF-0894 and send a credit note, or give us the delivery details if it is for a separate order? We will hold payment on INV-MF-0894 until this is resolved.

Kind regards,
Kettle and Kiln Cafés
