# SAFIRI TOURS - PROJECT STATUS

## 1. Project Overview

Safiri Tours is a Django-based tours and travel booking platform focused on Kenya, targeting both international tourists and domestic travellers.

## 2. Technology Stack

### Currently Used (Verified)
- Python (`.venv`)
- Django `6.1.4`
- Pillow `13.0.0` (for `Package.image` `ImageField`)
- Django Templates, HTML5, CSS3, Bootstrap (static assets under `bookings/static/bookings/`)
- SQLite (`BASE_DIR / 'db.sqlite3'` configured in `Safiri/settings.py`)

### Planned (Not Yet Installed or Implemented)
- Django REST Framework (DRF)
- JavaScript / AJAX integrations
- React.js
- M-Pesa Daraja API
- Pesapal API

## 3. Completed Features (Fully Implemented)

Verified against actual project files:
- **Django project & app setup (`Safiri/`, `bookings/`):** `bookings` registered in `INSTALLED_APPS`; SQLite database configured; `MEDIA_URL` / `MEDIA_ROOT`, `STATIC_URL`, `MESSAGE_TAGS`, `LOGIN_URL`, `LOGIN_REDIRECT_URL`, and `LOGOUT_REDIRECT_URL` configured in `Safiri/settings.py`; debug media serving configured in `Safiri/urls.py`.
- **Database models & applied migrations (`bookings/models.py`, `bookings/migrations/`):**
  - `Booking`: linked to `AUTH_USER_MODEL` and `Package`, with `STATUS_CHOICES` (`pending`, `awaiting_payment`, `paid`, `cancelled`), `amount_due`, `is_confirmed`, and computed properties `amount_paid`, `balance`, and `is_fully_paid`.
  - `ContactMessage`: `name`, `email`, `subject`, `message`, `is_read`, `created_at`.
  - `Package`: `title`, `location`, `description`, `price`, `days`, `max_persons`, `image`, `is_active`, `created_at`.
  - `Payment`: linked to `Booking` (`on_delete=models.PROTECT`, `related_name='payments'`), storing `provider`, `phone`, `amount`, `merchant_request_id`, unique `checkout_request_id`, unique `receipt_number`, `status` (`pending`, `success`, `failed`, `cancelled`), `result_code`, `result_desc`, `raw_callback` (`JSONField`), `created_at`, `updated_at`.
  - All 5 migrations (`0001_initial`, `0002_contactmessage`, `0003_package_booking_package`, `0004_booking_amount_due_booking_status`, `0005_payment`) are applied.
- **Django Admin configuration (`bookings/admin.py`):**
  - `BookingAdmin` with `confirm_for_payment` bulk action, `PaymentInline` (read-only), `list_editable = ('status', 'amount_due')`, and `save_model` keeping `is_confirmed` in sync with `status`.
  - `ContactMessageAdmin` and `PackageAdmin` registered.
  - `PaymentAdmin` registered as a read-only audit log (`has_add_permission = False`, `has_delete_permission = False`, all fields read-only).
- **Forms & validation (`bookings/forms.py`):**
  - `BookingForm` properly filters active packages (`is_active=True`), sets `'Custom trip (no package)'`, rejects past dates in `clean_travel_date()`, auto-fills `destination` from `package.location`, requires a package or destination, and enforces `package.max_persons`.
  - `ContactForm` and `RegisterForm` (with `form-control` styling applied in `__init__`).
- **Template architecture & static assets (`bookings/templates/bookings/`, `bookings/static/bookings/`):** `base.html`, `partials/_navbar.html`, and `partials/_footer.html` created; 16 templates extend `base.html` and reference static files via `{% static 'bookings/...' %}` and routes via `{% url 'bookings:...' %}`.
- **Informational page views & URLs (`bookings/views.py`, `bookings/urls.py`):** `home`, `about`, `services`, `blog`, `destination`, `tour`, `gallery`, `guides`, and `testimonial` routed under `/bookings/`.
- **Dynamic package listing (`bookings/views.py`, `bookings/templates/bookings/packages.html`):** Lists active `Package` records (`is_active=True`) with images/fallback image, KES pricing, duration, max persons, and `"Book Now"` links pre-selecting `?package=<pk>`.
- **Booking creation & contact submission (`bookings/views.py`, `booking.html`, `contact.html`):** `booking` associates `request.user` when logged in and supports `?package=<pk>` prefill; `contact` saves `ContactMessage` via POST with CSRF protection and flash alerts.
- **User registration, login, logout & customer dashboard (`bookings/views.py`, `bookings/urls.py`, `register.html`, `login.html`, `dashboard.html`):** Signup with auto-login, `LoginView`/`LogoutView`, and `@login_required` `dashboard` showing booking summary metrics, next trip, booking list, status badges, and conditional `"Pay now"` button.

## 4. Partially Completed Features

- **Payment integration (`bookings/models.py`, `bookings/views.py`, `bookings/urls.py`, `bookings/templates/bookings/pay.html`):**
  - The `Payment` audit model, `Booking` payment balance properties, `PaymentAdmin`, `/bookings/pay/<booking_id>/` route, `views.pay` ownership/status guard, and `pay.html` summary page are implemented.
  - Both payment buttons (`M-Pesa (coming next)` and `Pesapal (coming soon)`) remain disabled placeholders—there are no Daraja STK Push, Pesapal checkout, callback/IPN endpoints, provider verification, or `Payment` record creation views yet.
- **Booking CRUD (`bookings/views.py`, `bookings/templates/bookings/dashboard.html`):**
  - Customers can Create (`booking`) and Read (`dashboard`) bookings, and staff can manage them in `/admin/`.
  - User-facing **Update** (edit) and **Delete** (cancel) views/actions are not implemented yet.
- **Template content & navigation cleanup (`bookings/templates/bookings/`):**
  - Static paths and main nav links are converted, **but** `404.html` does not extend `base.html` and retains `"Travela"` branding, `partials/_navbar.html` links `"404 Page"` to `#`, `contact.html` still displays placeholder copy (`"New York, USA"`, `"htmlcodex.com/contact-form"`), `partials/_footer.html` has `"Your Site Name"` and unwired language/currency `<select>` forms, `index.html` search bar and newsletter forms are unwired, and `Lorem ipsum` / `"Travela"` text remains across multiple pages.

## 5. Outstanding Features (Not Implemented)

- **Django REST Framework (DRF) CRUD API:** `djangorestframework` is not installed; no serializers, API views/ViewSets, API permissions, or `/api/` routes exist.
- **M-Pesa Daraja API integration:** Environment credentials, access token/STK Push initiation, callback endpoint, transaction verification, and booking status transition to `paid`.
- **Pesapal API integration:** Checkout initiation, IPN handling, and payment verification.
- **Customer-facing Booking Update / Cancel views.**
- **Automated tests (`bookings/tests.py`):** File is empty (`0` tests).
- **Root `/` route & custom 404 handler:** `Safiri/urls.py` only routes `/admin/` and `/bookings/` (`/` returns 404).
- **React.js frontend:** Not started (per `AGENTS.md`, must wait until DRF APIs are ready).
- **Production configuration & security hardening:** Environment variables for secrets (`SECRET_KEY`, payment keys), `DEBUG = False`, `ALLOWED_HOSTS`, and production static/media serving.

## 6. Errors Discovered & Files Needing Attention

1. **`bookings/views.py` (Duplicate import & `dashboard` query issue):**
   - Lines 3 & 7: Duplicate import `from .forms import BookingForm, ContactForm`.
   - Line 90 (`dashboard`): `next_trip` filters `travel_date__gte=today` without excluding `status='cancelled'`, so a cancelled upcoming booking can appear as `"Your next trip"`.
2. **`bookings/templates/bookings/login.html`:**
   - Uses Django's default `AuthenticationForm`, whose inputs do not have Bootstrap's `form-control` class applied (unlike `RegisterForm` in `bookings/forms.py`).
3. **`Safiri/urls.py`:**
   - No root `path('', ...)` URL pattern; visiting `/` results in 404 (app home is at `/bookings/`).
4. **`bookings/templates/bookings/404.html` & `bookings/templates/bookings/partials/_navbar.html`:**
   - `404.html` does not extend `base.html` and still contains `"Travela"` title/header and raw `<form>` tags.
   - `_navbar.html` line 81 links `"404 Page"` to `#`, and opens `<div class="container-fluid position-relative p-0">` (line 51) which is closed in `base.html` (line 40).
5. **`bookings/templates/bookings/contact.html`, `partials/_footer.html`, `index.html`, `about.html`, `booking.html`, `packages.html`:**
   - Remaining placeholder text (`Lorem ipsum`, `Travela`, `"New York, USA"`, `"htmlcodex.com/contact-form"`, `"Your Site Name"`) and unwired search/newsletter/currency inputs.
6. **`bookings/tests.py`:**
   - Empty; needs unit and integration tests for models (`Booking` balance properties, `Payment`), forms (`BookingForm` validation), views, permissions, and admin actions.

## 7. Last Tests

Executed on `2026-12-10` in read-only mode (`-B` flag to prevent bytecode writes):
- `.venv\Scripts\python.exe -B manage.py check` → **Passed** (`System check identified no issues (0 silenced).`)
- `.venv\Scripts\python.exe -B manage.py showmigrations bookings` → **Passed** (All 5 migrations `[X]`: `0001_initial`, `0002_contactmessage`, `0003_package_booking_package`, `0004_booking_amount_due_booking_status`, `0005_payment`)
- `.venv\Scripts\python.exe -B manage.py test --noinput` → **Ran 0 tests in 0.000s (`NO TESTS RAN`)**
- `.venv\Scripts\python.exe -B -m pip list` → Verified installed packages: `Django 6.1.4`, `pillow 13.0.0`, `asgiref 3.13.0`, `sqlparse 0.6.1`, `tzdata 2026.6`.

## 8. Recent Changes

- **Verified since last status update:**
  - `bookings/models.py` & `bookings/migrations/0005_payment.py`: Added `Payment` audit model and `amount_paid`, `balance`, `is_fully_paid` properties on `Booking`.
  - `bookings/admin.py`: Added `confirm_for_payment` action, `PaymentInline`, `BookingAdmin.save_model` (`is_confirmed` sync), and read-only `PaymentAdmin`.
  - `bookings/forms.py`: Fixed `BookingForm` indentation bug, removed duplicate `ContactForm` and duplicate imports, added `clean_travel_date()` and `max_persons` validation, and added `form-control` styling to `RegisterForm`.
- **2026-12-10 (Current read-only inspection):** Re-inspected all project files and updated `PROJECT_STATUS.md` only. No application files, folders, database state, or migrations were modified.

## 9. Last Completed Task

Read-only verification of recent `Payment` model/migration, `admin.py`, and `forms.py` updates, and documentation of current project status in `PROJECT_STATUS.md`.

## 10. Next Task (Recommended)

1. **Small cleanup & automated tests before payment/API work:**
   - Remove the duplicate import in `bookings/views.py` and exclude `status='cancelled'` from `next_trip` in `views.dashboard`.
   - Write baseline tests in `bookings/tests.py` covering `BookingForm` validation (`clean_travel_date`, `max_persons`, destination auto-fill), `Booking` balance properties, `dashboard`/`pay` access rules, and `confirm_for_payment`.
2. **Next feature milestone (choose based on priority):**
   - **Option A (Payments):** Implement M-Pesa Daraja STK Push & secure callback verification using environment variables (`Payment` model and `pay.html` are already prepared for this).
   - **Option B (CRUD & DRF API):** Install `djangorestframework`, build serializers/ViewSets/routers under `/api/` for `Booking` and `Package`, and add customer booking edit/cancel actions.

## 11. Handover Notes

- `BookingForm` indentation and duplicate `ContactForm` bugs from the earlier inspection have been resolved in `bookings/forms.py`.
- `Payment` model (`0005_payment`) and `PaymentAdmin` audit protections are in place and ready for M-Pesa Daraja / Pesapal integration; keep secrets in environment variables and verify transactions server-side per `AGENTS.md`.
- `pay.html` currently renders `booking.amount_due` (line 25); once partial payments are supported, switch display/charge logic to `booking.balance`.
- `backup/` holds the 12 original un-converted `*.original.html` files.

## 12. Last Updated

2026-12-10
