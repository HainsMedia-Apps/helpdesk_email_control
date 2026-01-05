"""
Helpdesk Email Control - Override Functions
"""
import frappe
from helpdesk.utils import agent_only

@frappe.whitelist()
@agent_only
def merge_ticket_override(source, target):
    """
    Custom merge function that checks block_merge_emails setting.
    This replaces helpdesk.helpdesk.doctype.hd_ticket.api.merge_ticket
    """
    try:
        settings = frappe.get_doc('HD Settings')
        block_emails = settings.get('block_merge_emails')
    except Exception:
        block_emails = 0
    
    if block_emails:
        _merge_without_email(source, target)
    else:
        _merge_with_email(source, target)

def _merge_without_email(source, target):
    """Merge tickets without sending notification email"""
    from frappe.model.document import get_controller
    from helpdesk.helpdesk.doctype.hd_ticket.api import duplicate_list_retain_timestamp
    
    # Validate
    if not frappe.db.exists("HD Ticket", source):
        frappe.throw("Source ticket does not exist")
    if not frappe.db.exists("HD Ticket", target):
        frappe.throw("Target ticket does not exist")
    if source == target:
        frappe.throw("Source and target ticket cannot be same")
    
    controller = get_controller("HD Ticket")
    
    # Copy comments
    source_comments = frappe.db.get_list(
        "HD Ticket Comment", filters={"reference_ticket": source}, pluck="name"
    )
    duplicate_list_retain_timestamp("HD Ticket Comment", source_comments, target, controller)
    
    # Copy communications
    source_communications = frappe.db.get_list(
        "Communication",
        filters={"reference_doctype": "HD Ticket", "reference_name": source},
        pluck="name",
    )
    duplicate_list_retain_timestamp("Communication", source_communications, target, controller)
    
    # Copy attachments
    source_attachments = frappe.db.get_list(
        "File",
        filters={"attached_to_doctype": "HD Ticket", "attached_to_name": source},
        pluck="name",
    )
    duplicate_list_retain_timestamp("File", source_attachments, target, controller)
    
    # Close source ticket
    doc = frappe.get_doc("HD Ticket", source)
    doc.status = "Closed"
    doc.is_merged = 1
    doc.merged_with = target
    doc.save()
    
    # Add comment to target ticket (without triggering email)
    c = frappe.new_doc("HD Ticket Comment")
    c.commented_by = frappe.session.user
    c.reference_ticket = target
    source_link = frappe.utils.get_url("/helpdesk/tickets/" + str(source))
    c.content = f"Ticket <a href={source_link}> #{source}</a> has been merged with ticket #{target}."
    c.save()

def _merge_with_email(source, target):
    """Use original merge function with email notification"""
    from frappe.model.document import get_controller
    from helpdesk.helpdesk.doctype.hd_ticket.api import duplicate_list_retain_timestamp
    
    controller = get_controller("HD Ticket")
    
    # Copy comments
    source_comments = frappe.db.get_list(
        "HD Ticket Comment", filters={"reference_ticket": source}, pluck="name"
    )
    duplicate_list_retain_timestamp("HD Ticket Comment", source_comments, target, controller)
    
    # Copy communications
    source_communications = frappe.db.get_list(
        "Communication",
        filters={"reference_doctype": "HD Ticket", "reference_name": source},
        pluck="name",
    )
    duplicate_list_retain_timestamp("Communication", source_communications, target, controller)
    
    # Copy attachments
    source_attachments = frappe.db.get_list(
        "File",
        filters={"attached_to_doctype": "HD Ticket", "attached_to_name": source},
        pluck="name",
    )
    duplicate_list_retain_timestamp("File", source_attachments, target, controller)
    
    # Close source ticket
    doc = frappe.get_doc("HD Ticket", source)
    doc.status = "Closed"
    doc.is_merged = 1
    doc.merged_with = target
    doc.save()
    
    # Send merge notification email
    message = frappe._(
        "This ticket (#{0}) has been merged with ticket <a href = '/helpdesk/tickets/{1}'>#{1}</a>."
    ).format(source, target)
    controller.reply_via_agent(doc, message=message)
    
    # Add comment to target ticket
    c = frappe.new_doc("HD Ticket Comment")
    c.commented_by = frappe.session.user
    c.reference_ticket = target
    source_link = frappe.utils.get_url("/helpdesk/tickets/" + str(source))
    c.content = frappe._(f"Ticket <a href={source_link}> #{source}</a> has been merged with ticket #{target}.")
    c.save()

def load_helpdesk_overrides():
    """Placeholder for compatibility"""
    pass
