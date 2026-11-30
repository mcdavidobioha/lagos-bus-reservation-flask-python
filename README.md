# Lagos Bus Reservation System

A Flask and MySQL prototype for searching Lagos bus trips, making reservations, and managing routes and tickets from a staff dashboard.

> **Project status:** Legacy prototype, not a live booking service. The former hosted demo is unavailable. Do not run this checkout against a shared or production database.

## What the prototype covers

| Role | Workflow |
| --- | --- |
| Passenger | Search by origin and destination, select a trip, go through checkout, and view reservations in the account dashboard. |
| Administrator | Maintain routes, buses, stops and tickets; review reservations and transactions. |
| Driver | Sign in through a separate driver entry point and view the assigned bus and trip screens. |

## Booking flow

![Original flowchart for creating a reservation](flowchart/reservation.png)

```mermaid
flowchart LR
    Search[Search by origin and destination] --> Results[Review matching trips]
    Results --> Selection[Select a ticket]
    Selection --> Checkout[Checkout]
    Checkout --> Reservation[Reservation record]
    Reservation --> Account[Passenger dashboard]
    Reservation --> Staff[Staff reservation tools]
```

This is a high-level overview of the code, not a screenshot or a claim that live payments are supported. The repository includes more detailed [search](flowchart/search.png), [reservation](flowchart/reservation.png), and [admin](flowchart/control.png) diagrams.

## Code map

| Path | Purpose |
| --- | --- |
| [`app/__init__.py`](app/__init__.py) | Flask application and route registration |
| [`app/routes/`](app/routes/) | Search, reservations, passenger accounts, and staff controls |
| [`app/templates/`](app/templates/) | Jinja pages for public, passenger, and staff views |
| [`app/models/`](app/models/) | Flask-SQLAlchemy models |
| [`db/schema/lbrs.sql`](db/schema/lbrs.sql) | MySQL schema reference |
| [`db/model/lbrsmodel.mwb`](db/model/lbrsmodel.mwb) | MySQL Workbench model |

## Local development status

A clean local setup is not yet verified. If you revisit the prototype, set `DATABASE_URL` to a disposable local MySQL database and set `FLASK_SECRET_KEY` to a fresh value generated with `python3 -c 'import secrets; print(secrets.token_hex(32))'`. See [`.env.example`](.env.example) for the variable names. Do not commit your actual values.

The app no longer creates or drops tables on startup. Review the SQL dump before using it and use only synthetic data for local testing. The historical dependency export still needs cleanup before it can serve as a reproducible install guide.
