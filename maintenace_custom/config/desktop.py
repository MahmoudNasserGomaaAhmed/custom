from frappe import _

def get_data():
    return [
        {
            "module_name": "Maintenance Management",
            "type": "module",
            "label": _("Maintenance Management"),
            "color": "#589494",
            "icon": "octicon octicon-tools",
            "link": "List/Maintenance Intake/List",
            "onboard_present": 1,
        },
        {
            "label": _("Documents"),
            "items": [
                {
                    "type": "doctype",
                    "name": "Maintenance Intake",
                    "label": _("Maintenance Intake"),
                    "description": _("Intake of items for maintenance"),
                    "onboard": 1
                },
                {
                    "type": "doctype",
                    "name": "Maintenance Estimate",
                    "label": _("Maintenance Estimate"),
                    "description": _("Estimate for maintenance and spare parts")
                }
            ]
        }
    ]
