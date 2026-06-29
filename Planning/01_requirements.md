# System Requirements

## 1. User Types & Interactions

### Vendors
- Register/log in as a vendor
- Create, view, edit, delete their own Stores
- Add, view, edit, delete Products within their stores
- Receive email invoices when a buyer purchases their products

### Buyers
- Register/log in as a buyer
- Browse products across all stores
- Add products to a session-based cart
- Checkout: cart is cleared, invoice emailed to buyer
- Leave reviews on any product (verified if they purchased it)

### Any Authenticated User
- View their profile
- Request and complete a password reset via email (token expires in 15 minutes)
- Log out

### Unauthenticated Visitors
- View the homepage
- Register (choose role: vendor or buyer)
- Log in
- Request a password reset

---

## 2. Functional Requirements

| ID  | Requirement |
|-----|-------------|
| F01 | User registration with role selection (vendor / buyer) |
| F02 | User login / logout with session management |
| F03 | Password reset via email with expiring token |
| F04 | Vendors can CRUD their stores |
| F05 | Vendors can CRUD products within their stores |
| F06 | Buyers can browse all products across all stores |
| F07 | Session-based shopping cart (add, remove, update quantity, clear) |
| F08 | Checkout: empties cart, builds invoice, emails buyer |
| F09 | Verified review: user purchased the product |
| F10 | Unverified review: user did not purchase the product |
| F11 | Role-based access control (vendors see vendor dashboard; buyers see buyer pages) |
| F12 | Login required for cart, checkout, and review submission |

---

## 3. Non-Functional Requirements

- **Security**: CSRF protection on all forms; passwords hashed with Django's PBKDF2+SHA256; reset tokens hashed with SHA-256 before DB storage; tokens expire after 15 minutes.
- **Performance**: SQLite for development; swap to MariaDB/MySQL for production via a single settings change.
- **Reliability**: Graceful error pages (404, 403, 500); form validation with user feedback.
- **Maintainability**: Two focused apps (`accounts`, `store`); Django admin enabled for all models.
