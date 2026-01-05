"""
Helpdesk Email Control
"""
__version__ = '1.0.0'

def _load_overrides():
    """Load overrides after frappe is ready"""
    try:
        import frappe
        if frappe.db and frappe.db.get_value('Module Def', {'app_name': 'helpdesk'}):
            from helpdesk_email_control.overrides import load_helpdesk_overrides
            load_helpdesk_overrides()
    except Exception as e:
        pass

# Try to load immediately
_load_overrides()
