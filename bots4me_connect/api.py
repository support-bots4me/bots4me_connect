import frappe


def has_app_permission():
	"""Show the apps-screen entry only to users who may open the setup page.

	The page is limited to System Managers, because only they can create the
	integration user and its API keys. Nothing else happens here.
	"""
	return "System Manager" in frappe.get_roles()
