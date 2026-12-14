\# Safiri Tours: Online Safari Booking and Payment Platform



Safiri Tours is a web application for discovering, booking and paying for guided trips in Kenya (wildlife safaris, coastal escapes and local getaways). It is built with Django and has two front ends over one backend: server-rendered Django templates (Travela theme) and a React (Vite) app that uses a Django REST Framework API.



Safiri Tours is a new business concept. Prices are indicative planning figures, and payments run in the M-Pesa sandbox only.



\## Features



\- 15 trip packages in three categories: Wild Kenya, Coastal Escapes, Local Getaways (managed from the Django admin, with filters)

\- Register, log in and log out

\- Book a package or a custom trip (login required)

\- Customer dashboard: booking status, summary, cancel a booking

\- "Confirm first, then pay" workflow: an agent reviews the booking in the admin, sets the amount due and confirms it; the customer then pays online

\- M-Pesa (Safaricom Daraja STK Push, sandbox) payments, from both front ends

\- Contact form with an embedded map, admin back office for packages, bookings, payments and messages

\- REST API under /api/ (packages, contact, bookings, auth, payment status)



\## Tech stack



Python, Django 6.1, Django REST Framework, django-cors-headers, SQLite, Pillow, python-decouple, requests, Bootstrap (Travela template), React, Vite, axios, react-router-dom.



\## Setup



Requires Python 3.12+ and Node.js 20+.



&#x20;   git clone https://github.com/JoelDataInsights/Safiri-tours.git

&#x20;   cd Safiri-tours

&#x20;   python -m venv .venv

&#x20;   .venv\\Scripts\\Activate.ps1

&#x20;   python -m pip install -r requirements.txt

&#x20;   copy .env.example .env



Open .env and set SECRET\_KEY to a long random string (letters and digits, no #). M-Pesa values can stay empty unless you want to test payments with your own Daraja sandbox credentials.



&#x20;   python manage.py migrate

&#x20;   python manage.py loaddata sample\_packages.json

&#x20;   python manage.py createsuperuser

&#x20;   python manage.py runserver



React front end, in a second terminal:



&#x20;   cd frontend

&#x20;   npm install

&#x20;   npm run dev



\## URLs



\- Django site: http://localhost:8000/bookings/

\- Admin: http://localhost:8000/admin/

\- API root: http://localhost:8000/api/

\- React app: http://localhost:5173



Use localhost for both servers (not 127.0.0.1) so login cookies work.



\## Try it



1\. Log in to /admin/ and check the packages (upload photos if you like).

2\. Register a customer and make a booking.

3\. In the admin, set the booking to "Confirmed, awaiting payment" and enter an amount due.

4\. The customer dashboard now shows Pay now (needs Daraja sandbox credentials in .env).



Test accounts (replace before submitting):



\- Admin: REPLACE\_ME / REPLACE\_ME

\- Customer: REPLACE\_ME / REPLACE\_ME



\## Security notes



\- Secrets are read from .env (not committed); .env.example lists the variables

\- Booking amounts are calculated and stored on the server, never taken from the browser

\- Customers can only see and cancel their own bookings; paid bookings cannot be cancelled online

\- Payment settlement is idempotent and the amount is checked

\- CSRF protection on all forms and API writes



\## Known limitations



\- Payments use the Daraja sandbox only; no real money moves

\- The result is confirmed by polling Safaricom; a callback endpoint is not yet in place, so receipts are not stored

\- Pesapal (card payments) is not implemented

\- Automated tests are not yet written

\- Some Travela template text and photos are still placeholders; testimonials, guides and blog articles are hidden until real content exists

\- Uploaded package photos are not in the repository (media/ is ignored)



\## Sustainable Development Goals



\- SDG 8 Decent Work and Economic Growth: digital tools for tourism SMEs

\- SDG 9 Industry, Innovation and Infrastructure: mobile-money integration and online booking infrastructure



\## Credits



Base theme: Travela by HTML Codex, distributed by ThemeWagon.

Banner photo by Simon Spring on Unsplash.

