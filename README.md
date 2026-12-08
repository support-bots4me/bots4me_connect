# BOTS4.me Connect

A guided setup page that shows ERPNext users how to connect their site to
[BOTS4.me](https://bots4.me/products/?utm_source=frappe_marketplace&utm_medium=listing&utm_campaign=erpnext_connect),
an external service by TreeLab OÜ (Estonia).

BOTS4.me's apps run on BOTS4.me's servers and work with ERPNext through the Frappe REST API,
using the API key and API secret of an integration user. This app contains no business logic
and makes no network calls. It only adds the page **BOTS4.me Connect** (`/app/bots4me-connect`),
visible to System Managers, and an entry on the apps screen.

You need a BOTS4.me account to use the service.

## What the page shows

1. **Create an integration user** "BOTS4.me Integration" with the roles Sales User,
   Purchase User, Stock User, Accounts User, Sales Master Manager and Purchase Master Manager.
   Without the two Master Manager roles ERPNext hides prices from the API.
   A button opens an empty New User form; you fill it in and save it yourself.
2. **Generate the API key and API secret**: open the user, Settings tab, API Access,
   Generate Keys. The API Secret is shown once.
3. **Enter them in BOTS4.me**: the ERPNext URL (the page shows this site's address),
   the API Key and the API Secret.

Apps that work with ERPNext today (ERPNext 15 and 16): Mail2ERP (customer orders and RFQs
from email go into ERPNext) and AutoCASH (payment reminders for overdue invoices).
All apps: [bots4.me/products](https://bots4.me/products/?utm_source=frappe_marketplace&utm_medium=listing&utm_campaign=erpnext_connect).

## Your data

- BOTS4.me accesses the records of the apps you switch on in BOTS4.me, through the API key,
  and only as far as the integration user's roles allow.
- BOTS4.me encrypts the API key and secret with RSA-2048 the moment you save them.
- To stop access, generate new keys for the integration user or disable the user.
- This app sends no data, stores no data and creates no users, roles or keys.

Privacy policy: [bots4.me/privacy-policy](https://bots4.me/privacy-policy/?utm_source=frappe_marketplace&utm_medium=listing&utm_campaign=erpnext_connect)

## Screenshots

<!-- Placeholders: add the PNG files before publishing. -->
- `docs/screenshots/01-setup-page.png`: the BOTS4.me Connect page
- `docs/screenshots/02-new-user-form.png`: the New User form opened from the page
- `docs/screenshots/03-api-access.png`: Settings tab, API Access, Generate Keys

## Compatibility

Frappe Framework and ERPNext version 15 and version 16. Requires ERPNext.

## Installation

On Frappe Cloud, install it from the Marketplace. On your own bench:

```bash
bench get-app https://github.com/support-bots4me/bots4me_connect
bench --site your-site install-app bots4me_connect
```

## Support

- Setup guide: [bots4.me/guide-getting-connected](https://bots4.me/guide-getting-connected/?utm_source=frappe_marketplace&utm_medium=listing&utm_campaign=erpnext_connect#erpnext-guide)
- Email: support@bots4.me

## Licence

MIT. See [LICENSE](LICENSE). Publisher: TreeLab OÜ.
