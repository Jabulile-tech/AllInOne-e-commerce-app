# UI Layout Plan

## Navigation Bar (all pages)
- Logo / site name (links to homepage)
- If not logged in: [Login] [Register]
- If logged in as Vendor: [My Stores] [Logout] (username shown)
- If logged in as Buyer: [Browse Products] [My Cart (n)] [Logout] (username shown)

---

## Pages

### Public Pages
| Page | URL | Description |
|------|-----|-------------|
| Homepage | `/` | Landing page with links to register/login |
| Register | `/accounts/register/` | Form: username, email, password, role (vendor/buyer) |
| Login | `/accounts/login/` | Form: username, password |
| Request Password Reset | `/accounts/password-reset/` | Form: email address |
| Password Reset | `/accounts/reset/<token>/` | Form: new password + confirm |

### Vendor Pages
| Page | URL | Description |
|------|-----|-------------|
| Vendor Dashboard | `/vendor/dashboard/` | List of vendor's stores with add/edit/delete |
| Store Detail | `/vendor/stores/<id>/` | List of products in store with add/edit/delete |
| Add Store | `/vendor/stores/add/` | Form to create a new store |
| Edit Store | `/vendor/stores/<id>/edit/` | Edit store name/description |
| Add Product | `/vendor/stores/<id>/products/add/` | Form: name, description, price, stock, image |
| Edit Product | `/vendor/products/<id>/edit/` | Edit product fields |

### Buyer Pages
| Page | URL | Description |
|------|-----|-------------|
| Product Listing | `/store/products/` | All products from all stores, with search |
| Product Detail | `/store/products/<id>/` | Product info + add-to-cart form + reviews |
| Cart | `/store/cart/` | Cart items, quantities, subtotals, total, checkout button |
| Checkout Confirm | `/store/checkout/` | Order summary before placing order |
| Order Success | `/store/order-success/<id>/` | Confirmation page with order number |
| Leave Review | `/store/products/<id>/review/` | Form: rating (1–5), comment |

---

## Key UX Decisions
- Flash messages (Django messages framework) used for success/error feedback on all actions.
- Cart item count displayed in the navbar badge for buyers.
- Vendor cannot view cart or checkout pages; buyers cannot view vendor dashboard.
- Responsive layout using minimal inline CSS (no external framework dependency).
