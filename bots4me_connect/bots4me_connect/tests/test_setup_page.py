import frappe

try:  # Frappe v16
	from frappe.tests import IntegrationTestCase as BaseTestCase
except ImportError:  # Frappe v15
	from frappe.tests.utils import FrappeTestCase as BaseTestCase

from bots4me_connect.api import has_app_permission


class TestSetupPage(BaseTestCase):
	def test_page_is_installed(self):
		self.assertTrue(frappe.db.exists("Page", "bots4me-connect"))

	def test_page_is_for_system_managers_only(self):
		roles = {d.role for d in frappe.get_doc("Page", "bots4me-connect").roles}
		self.assertEqual(roles, {"System Manager"})

	def test_page_assets_load(self):
		page = frappe.get_doc("Page", "bots4me-connect")
		page.load_assets()
		self.assertIn("bots4me-connect", page.script)
		self.assertIn("API Access", page.script)
		self.assertTrue(page.style)

	def test_template_has_no_plain_apostrophe(self):
		# Frappe puts the page template into a single-quoted JS string; a plain apostrophe
		# breaks the page script in the desk (SyntaxError). Use &#39; in the HTML instead.
		path = frappe.get_app_path(
			"bots4me_connect", "bots4me_connect", "page", "bots4me_connect", "bots4me_connect.html"
		)
		with open(path, encoding="utf-8") as f:
			self.assertNotIn("'", f.read())

	def test_apps_screen_permission(self):
		frappe.set_user("Administrator")
		self.assertTrue(has_app_permission())
		frappe.set_user("Guest")
		try:
			self.assertFalse(has_app_permission())
		finally:
			frappe.set_user("Administrator")
