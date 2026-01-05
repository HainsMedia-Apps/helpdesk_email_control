"""
Installation and setup functions
"""
import frappe

def after_install():
    """Run after app installation"""
    create_custom_fields()
    load_overrides()
    frappe.db.commit()
    print("✅ Helpdesk Email Control installed successfully")

def create_custom_fields():
    """Create custom fields for HD Settings and HD Customer"""
    
    # Custom field for HD Settings: Block Merge Notification Emails
    if not frappe.db.exists('Custom Field', {'dt': 'HD Settings', 'fieldname': 'block_merge_emails'}):
        custom_field = frappe.get_doc({
            'doctype': 'Custom Field',
            'dt': 'HD Settings',
            'label': 'Block Merge Notification Emails',
            'fieldname': 'block_merge_emails',
            'fieldtype': 'Check',
            'default': '1',
            'insert_after': 'skip_email_workflow',
            'description': 'Prevent emails from being sent when tickets are merged'
        })
        custom_field.insert()
        print("✅ Created custom field: Block Merge Notification Emails")
    
    # Custom field for HD Customer: ERPNext Customer link
    if not frappe.db.exists('Custom Field', {'dt': 'HD Customer', 'fieldname': 'erpnext_customer'}):
        custom_field = frappe.get_doc({
            'doctype': 'Custom Field',
            'dt': 'HD Customer',
            'label': 'ERPNext Customer',
            'fieldname': 'erpnext_customer',
            'fieldtype': 'Link',
            'options': 'Customer',
            'insert_after': 'customer_name',
            'description': 'Link to ERPNext Customer record'
        })
        custom_field.insert()
        print("✅ Created custom field: ERPNext Customer")

def load_overrides():
    """Load helpdesk overrides"""
    from helpdesk_email_control.overrides import load_helpdesk_overrides
    load_helpdesk_overrides()
    print("✅ Helpdesk email control overrides loaded")
