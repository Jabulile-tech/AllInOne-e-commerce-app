# Data Model

## `accounts` app

### UserProfile
| Field | Type | Notes |
|-------|------|-------|
| user | OneToOneField(User) | CASCADE delete |
| role | CharField(10) | choices: `vendor`, `buyer` |

### ResetToken
| Field | Type | Notes |
|-------|------|-------|
| user | ForeignKey(User) | CASCADE delete |
| token | CharField(64) | SHA-256 hash of raw token; unique |
| expiry_date | DateTimeField | `timezone.now() + 15 min` |
| used | BooleanField | default False |

---

## `store` app

### Store
| Field | Type | Notes |
|-------|------|-------|
| vendor | ForeignKey(User) | CASCADE delete |
| name | CharField(150) | |
| description | TextField | blank=True |
| created_at | DateTimeField | auto_now_add |

### Product
| Field | Type | Notes |
|-------|------|-------|
| store | ForeignKey(Store) | CASCADE delete |
| name | CharField(150) | |
| description | TextField | blank=True |
| price | DecimalField(10,2) | |
| stock | PositiveIntegerField | |
| created_at | DateTimeField | auto_now_add |

### Order
| Field | Type | Notes |
|-------|------|-------|
| buyer | ForeignKey(User) | CASCADE delete |
| created_at | DateTimeField | auto_now_add |
| total | DecimalField(10,2) | calculated at checkout |

### OrderItem
| Field | Type | Notes |
|-------|------|-------|
| order | ForeignKey(Order) | CASCADE delete |
| product | ForeignKey(Product) | SET_NULL on delete |
| quantity | PositiveIntegerField | |
| unit_price | DecimalField(10,2) | snapshot of price at purchase time |

### Review
| Field | Type | Notes |
|-------|------|-------|
| product | ForeignKey(Product) | CASCADE delete |
| reviewer | ForeignKey(User) | CASCADE delete |
| rating | PositiveSmallIntegerField | 1–5 |
| comment | TextField | blank=True |
| verified | BooleanField | True if buyer purchased product |
| created_at | DateTimeField | auto_now_add |

---

## Entity Relationships (summary)

```
User (Django built-in)
 ├─ UserProfile  (1:1)
 ├─ Store        (1:many — vendor's stores)
 ├─ Order        (1:many — buyer's orders)
 ├─ Review       (1:many — reviews left by user)
 └─ ResetToken   (1:many — password reset tokens)

Store
 └─ Product  (1:many)

Order
 └─ OrderItem  (1:many)
      └─ Product  (many:1)

Product
 └─ Review  (1:many)
```
