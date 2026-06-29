# Access Control & Security

## Authentication
- Django's built-in `django.contrib.auth` handles login/logout/session.
- `@login_required` decorator applied to all protected views.
- Unauthenticated users trying to reach protected pages are redirected to `/accounts/login/`.

## Authorisation (Role-Based)
- Roles are stored in a `UserProfile` model with a `role` field (`vendor` | `buyer`).
- Two Django Groups are created via a data migration: **Vendors** and **Buyers**.
- Custom `@vendor_required` and `@buyer_required` decorators check `request.user.userprofile.role`.
- Vendors attempting buyer-only pages (cart, checkout) receive HTTP 403.
- Buyers attempting vendor-only pages (dashboard, product management) receive HTTP 403.
- Vendors can only edit/delete their own stores and products (ownership check in every view).

## Password Reset Security
- A cryptographically random token is generated with `secrets.token_urlsafe(32)`.
- The raw token is sent in the email URL; only its SHA-256 hash is stored in the database.
- Token expires in **15 minutes** (`expiry_date = timezone.now() + timedelta(minutes=15)`).
- Tokens are single-use: marked `used=True` immediately after a successful reset.
- Expired or already-used tokens show an error page; they are deleted from the database.

## CSRF Protection
- Django's `CsrfViewMiddleware` is enabled — all POST forms include `{% csrf_token %}`.

## Data Security
- Passwords are stored using Django's default PBKDF2+SHA256 hasher — never plain text.
- Email addresses are never shown to other users.
- Sessions use Django's signed cookie + server-side session storage.

## Database
- Development: SQLite (zero-config).
- Production switch: set `ENGINE` to `django.db.backends.mysql` and fill in credentials in `settings.py` (or, preferably, via environment variables / `.env` file).
