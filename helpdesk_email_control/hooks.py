app_name = "helpdesk_email_control"
app_title = "Helpdesk Email Control"
app_publisher = "HainsMedia"
app_description = "Control and customize email notifications for Frappe Helpdesk, including merge notification blocking and email queue management"
app_email = "apps@hainsmedia.com"
app_license = "mit"
app_version = "1.0.0"

required_apps = ["frappe", "helpdesk"]

after_install = "helpdesk_email_control.install.after_install"
after_migrate = ["helpdesk_email_control.overrides.load_helpdesk_overrides"]

# Override whitelisted methods - this runs BEFORE whitelist cache is built
override_whitelisted_methods = {
    "helpdesk.helpdesk.doctype.hd_ticket.api.merge_ticket": "helpdesk_email_control.overrides.merge_ticket_override"
}
