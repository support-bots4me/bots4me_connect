app_name = "bots4me_connect"
app_title = "BOTS4.me Connect"
app_publisher = "TreeLab OÜ"
app_description = "Guided setup page for connecting ERPNext to BOTS4.me (external service) with an integration user's API key"
app_email = "support@bots4.me"
app_license = "mit"

# The setup steps name ERPNext roles (Sales User, Purchase User, Stock User, ...),
# so the app is only useful on a site that has ERPNext.
required_apps = ["frappe/erpnext"]

# This app adds one desk page (BOTS4.me Connect) and an entry on the apps screen.
# It has no business logic, no scheduler events, no doc events, no fixtures and
# makes no outbound network calls. It does not change the site's branding.
add_to_apps_screen = [
	{
		"name": "bots4me_connect",
		"logo": "/assets/bots4me_connect/images/bots4me_logo.png",
		"title": "BOTS4.me Connect",
		"route": "/app/bots4me-connect",
		"has_permission": "bots4me_connect.api.has_app_permission",
	}
]
