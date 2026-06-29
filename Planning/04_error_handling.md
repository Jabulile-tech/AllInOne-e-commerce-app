# Error Handling & Recovery Plan

## HTTP Error Pages
| Error | Cause | Response |
|-------|-------|----------|
| 400 Bad Request | Malformed form data | Re-render form with validation errors |
| 403 Forbidden | Wrong role accessing page | Render `403.html` with a message |
| 404 Not Found | Object (store/product) does not exist | Django's default 404 page (custom template optional) |
| 500 Server Error | Unexpected exception | Django's default 500 page (DEBUG=False in production) |

## Form Validation
- All forms validated server-side using Django `ModelForm` / `Form` with clean methods.
- Client-side `required` attributes on inputs for basic UX feedback.
- Validation errors displayed inline next to the relevant field.

## Email Failures
- If `email.send()` raises an `SMTPException`, a `try/except` catches it and shows a user-friendly error message instead of a 500.
- The password-reset endpoint always returns the "email sent" page regardless of whether the email address exists (prevents user enumeration).

## Cart / Session Failures
- If a product in the session cart has been deleted, it is silently skipped when rendering the cart.
- If session data is missing (expired or cleared), the cart is treated as empty.

## Checkout Failures
- Checkout is wrapped in a database transaction (`django.db.transaction.atomic`). If any part fails (e.g., stock update, order creation), the entire transaction is rolled back and the user sees an error message.
- Stock is checked before checkout; if a product is out of stock, the buyer is notified before order creation.

## Password Reset Failures
| Scenario | Handling |
|----------|----------|
| Token not found | Render "invalid token" page |
| Token expired | Delete token, render "expired token" page |
| Token already used | Render "invalid token" page |
| Passwords don't match | Re-render reset form with error |

## Concurrency
- Order creation and stock decrement use `select_for_update()` to prevent race conditions when multiple buyers check out the same product simultaneously.
