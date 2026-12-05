# Supplier price XLSX verification, December 5, 2026

Purchasing Buyer exported the supplier offers for Ziziwork Retail & Wholesale from Material. Demo Product One-One from Ziddleman & Sons showed $9.00. The CSV matched the pre-fix download byte for byte. [Screen and download names](purchasing-export.json) · [CSV](supplier.csv)

The regenerated SupplierOffers worksheet stores unit price G2 as numeric 9 with the built-in two-decimal format 40. Currency H2 contains USD. LibreOffice Calc opened each workbook read-only and evaluated `SUM(G2:G2)` in a temporary cell. It returned 9 for the corrected workbook and 0 for the earlier text cell. The downloaded files were preserved as received. [Corrected workbook](supplier.xlsx) · [Prior workbook](../../2026-12-05-boss-verification/operations/supplier.xlsx) · [Cell types and calculated results](workbook-check.json)

The PurchasingSuppliers regression renders the buyer’s XLSX, reads the SupplierOffers worksheet from the returned bytes, and checks that the imported unit price is the number 9 and the currency is USD. The original screen failed the numeric type assertion. The corrected screen passed all 4 PurchasingSuppliers checks. ProductsSuppliers passed 22/22, including the service’s existing string-price contract. [Regression results](regression.json)
