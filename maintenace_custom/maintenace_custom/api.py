import frappe
from frappe.model.mapper import get_mapped_doc

@frappe.whitelist()
def make_quotation_from_estimate(source_name, target_doc=None):
    def set_missing_values(source, target):
        target.quotation_to = "Customer"
        target.party_name = source.customer
        target.run_method("set_missing_values")

    return get_mapped_doc(
        "Maintenance Estimate",
        source_name,
        {
            "Maintenance Estimate": {
                "doctype": "Quotation",
                "field_map": {
                    "customer": "party_name"
                },
                "validation": {
                    "docstatus": ["=", 1]
                }
            },
            "spare_parts": {
                "doctype": "Quotation Item",
                "field_map": {
                    "item_code": "item_code",
                    "qty": "qty",
                    "uom": "uom",
                    "rate": "rate"
                },
                "table_field": "items"  # ✅ هنا الحل!
            }
        },
        target_doc,
        set_missing_values
    )
