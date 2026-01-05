# Helpdesk Email Control

Control and customize email notifications for Frappe Helpdesk, including merge notification blocking and customer linking.

## Features

- **Block Merge Notification Emails**: Toggle to prevent email notifications when tickets are merged
- **ERPNext Customer Linking**: Link Helpdesk customers to ERPNext Customer records for better integration

## Prerequisites

- Frappe Framework v15.x
- ERPNext v15.x (for customer linking feature)
- Frappe Helpdesk v1.x

## Installation

### Method 1: From Local Directory
```bash
# Copy the app to your bench
cp -r helpdesk_email_control ~/frappe-bench/apps/

# Install on your site
cd ~/frappe-bench
bench --site yoursite.com install-app helpdesk_email_control

# Restart
bench restart
```

### Method 2: From Git Repository (if hosted on GitHub)
```bash
# Get the app
cd ~/frappe-bench
bench get-app https://github.com/yourusername/helpdesk_email_control.git

# Install on your site
bench --site yoursite.com install-app helpdesk_email_control

# Restart
bench restart
```

## Usage

### Block Merge Notification Emails

1. Go to **HD Settings** (Helpdesk → Setup → Settings)
2. Navigate to the **Workflow** tab
3. Find the **"Block Merge Notification Emails"** checkbox
4. **Check** to disable merge notification emails
5. **Uncheck** to enable merge notification emails (default Helpdesk behavior)

**When enabled:**
- Tickets merge successfully
- Comments are added to both tickets
- Attachments and communications are transferred
- **No email notification is sent** to the customer about the merge

**When disabled:**
- Standard Helpdesk behavior
- Merge notification email is sent to the customer

### Link Helpdesk Customers to ERPNext

1. Go to **HD Customer** list
2. Open any customer record
3. Use the **"ERPNext Customer"** field to link to an existing Customer in ERPNext
4. This enables cross-referencing between Helpdesk tickets and ERPNext transactions

## How It Works

The app uses Frappe's `override_whitelisted_methods` hook to replace the `merge_ticket` function in Helpdesk's API. When a merge is initiated:

1. Check HD Settings for `block_merge_emails` flag
2. If enabled: Execute merge logic without calling `controller.reply_via_agent()`
3. If disabled: Use standard merge logic (sends email notification)

The override is registered via hooks.py and loaded automatically when the app is installed.

## Features Added to Helpdesk

### Custom Fields

**HD Settings:**
- `block_merge_emails` (Check): Toggle for merge email notifications

**HD Customer:**
- `erpnext_customer` (Link → Customer): Link to ERPNext Customer record

## Compatibility

| Component | Version |
|-----------|---------|
| Frappe Framework | v15.x |
| ERPNext | v15.x |
| Frappe Helpdesk | v1.x |

## Updates and Maintenance

This app survives:
- ✅ Bench restarts
- ✅ Helpdesk app updates
- ✅ ERPNext updates
- ✅ Frappe framework updates (`bench update`)
- ✅ OS updates
- ✅ Site backup/restore

The app will continue working seamlessly after system updates.

## Uninstallation
```bash
bench --site yoursite.com uninstall-app helpdesk_email_control
```

**Note:** Custom fields will remain in the database after uninstallation. To remove them:
1. Go to **Customize Form**
2. Select **HD Settings** or **HD Customer**
3. Delete the custom fields manually

## Troubleshooting

### Merge emails still being sent

1. Verify the app is installed: `bench --site yoursite.com list-apps`
2. Check HD Settings → "Block Merge Notification Emails" is checked
3. Clear cache: `bench --site yoursite.com clear-cache`
4. Restart: `bench restart`

### App not appearing after installation

1. Run: `bench build --app helpdesk_email_control`
2. Restart: `bench restart`
3. Clear browser cache

## Support

For issues, questions, or feature requests:
- **Email**: apps@hainsmedia.com
- **Create an issue** on the GitHub repository

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License

Copyright (c) 2026 HainsMedia

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## Changelog

### v1.0.0 (2026-01-05)
- Initial release
- Block merge notification emails feature
- ERPNext customer linking feature
- Full integration with Frappe Helpdesk

## Author

**HainsMedia**
- Website: https://hainsmedia.com
- Email: apps@hainsmedia.com
