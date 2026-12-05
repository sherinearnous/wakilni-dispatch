# Wakilni Dispatch

Delivery, routing and warehouse optimization for Wakilni's B2B line (warehouse WH001, Dekwaneh), built for ENMG 642 Lean Engineering Concepts on the INDE 513 database.

- **/** : Wakilni Dispatch (admin, driver and warehouse-associate logins)
- **/db/** : the INDE 513 database website, reading the same live database

## What is in this repository

| File | Purpose |
| --- | --- |
| `wakilni_app.zip` | The application: `Wakilni Dispatch/` (Flask app and optimizer), `Website/` (INDE 513 database site), `Warehouse Blueprints and Routing/`, `wsgi.py`, and the live SQLite database |
| `unpack.py` | Build step that unzips the application into `app/` |
| `render.yaml` | Render service definition (build and start commands, environment) |
| `requirements.txt` | Python packages (Flask, gunicorn) |

## Run it locally

Unzip `wakilni_app.zip`, install Flask (`pip install flask`), then run `python wsgi.py` inside the unzipped folder and open http://127.0.0.1:8100.

## Hosting notes

- Render's free plan keeps the service awake through a self-ping every 10 minutes, so the live clock keeps running.
- The SQLite file lives on the instance's disk. A redeploy or platform restart resets it to the copy in `wakilni_app.zip`, after which the engine catches up to the current time.
- **Editing the database site:** sign in to Wakilni Dispatch as admin, then open the database site from the sidebar. Admins can add and edit orders, shipments and every other record; new records use the current time, and new WH001 orders are picked up by Dispatch within about 20 seconds. Visitors who are not signed in can browse the live data read-only.
