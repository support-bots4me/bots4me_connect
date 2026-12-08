// BOTS4.me Connect: a read-only setup page. It renders the bundled template,
// shows this site's own address and can open an empty New User form.
// It makes no network calls and creates nothing by itself.
frappe.pages["bots4me-connect"].on_page_load = function (wrapper) {
	const page = frappe.ui.make_app_page({
		parent: wrapper,
		title: __("BOTS4.me Connect"),
		single_column: true,
	});

	const $body = $(frappe.render_template("bots4me_connect", {})).appendTo(page.main);

	// The ERPNext URL to enter in BOTS4.me is this site's own address.
	$body.find(".b4m-site-url").text(frappe.urllib.get_base_url());

	// Opens the standard New User form with the suggested name filled in.
	// The user still chooses the email, the roles and saves the form.
	$body.find(".b4m-new-user").on("click", function () {
		frappe.new_doc("User", { first_name: "BOTS4.me", last_name: "Integration" });
	});
};
