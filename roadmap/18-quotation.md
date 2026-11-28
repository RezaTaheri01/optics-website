# Phase 18 — Request Quotation

## Goal
Provide a simple B2B quote workflow without ecommerce complexity.

## Inspiration
### Primary: Thorlabs
Use for:
- product-level request/quote CTA
- technical product context

### Secondary: phy-labs
Use for:
- product inquiry flow

### Secondary: Veerayco
Use for:
- corporate inquiry/customer relationship tone

## Models

### QuoteRequest
- customer_name
- company
- email
- phone
- country
- message
- status
- created_at
- updated_at

### QuoteRequestItem
- quote_request
- product
- quantity

## Statuses
- New
- Contacted
- Quoted
- Closed

## Workflow
```text
Product
  ↓
Request Quote
  ↓
Quote Basket
  ↓
Customer Information
  ↓
Submit
  ↓
QuoteRequest
  ↓
Wagtail Admin
  ↓
Staff follows up
```

## Tasks
- [ ] Add Request Quote button.
- [ ] Add product to quote.
- [ ] Add/remove products.
- [ ] Update quantities.
- [ ] Add customer form.
- [ ] Validate input.
- [ ] Save request.
- [ ] Send notification email.
- [ ] Add Wagtail quote admin.
- [ ] Add status workflow.
- [ ] Add success page.
- [ ] Add English/Persian.
- [ ] Test spam protection.

## Rule
Do not build checkout/payment/inventory unless a future requirement demands it.

## Acceptance criteria
A visitor can request a quotation for one or multiple products, and staff can manage the request from Wagtail.

## Commit
`feat: add quotation workflow`
