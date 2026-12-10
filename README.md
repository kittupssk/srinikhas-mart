# Srinikha's Mart

A mini grocery store website made for a Grade IV school exhibition. Shoppers pick products, add them to a basket, and at checkout see an itemised bill with a UPI QR code for the exact total. The code can be scanned with PhonePe, Google Pay, Paytm or any other UPI app.

## Files

| File | What it is |
|---|---|
| `index.html` | The website |
| `products.xlsx` | The product list. The website reads it every time the page loads. |

## Changing products or prices

1. Download `products.xlsx`, open it in Excel and edit the **Products** sheet. The **How to edit** sheet explains each column.
2. Upload the edited file back to this repository, replacing the old one:
   **Add file → Upload files**, drop in `products.xlsx`, then **Commit changes**.
3. Within a minute or two the website shows the new list. Refresh the page if it was already open.

Rules for the sheet:
- Keep the column headings exactly as they are.
- **Product Name** must be unique.
- **Price** is a number only, for example `70`.
- **Picture Shape** is one of: sack, packet, box, bottle, bar, tub, fruit.
- **Colour** is a hex code such as `#f4a261`, or a colour name such as `red`.
- Set **In Stock** to `No` to hide a product without deleting it.

If the sheet can't be read, the website falls back to its built-in sample list.

## Setting the UPI ID

On the website, click **Shop settings** and enter your PhonePe UPI ID (PhonePe → Profile → UPI ID). It is saved only in that browser on that device and is never stored in this repository.

## Payments

The QR code uses the standard `upi://pay` format with the payee's UPI ID, the name and the bill total. The website cannot see whether a payment arrived, so check your UPI app, then click **Payment received** to start the next bill.

Products and prices are sample values for the school exhibition.
