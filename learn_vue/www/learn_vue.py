import frappe
import json
import os
from frappe.utils import get_system_timezone

def get_context(context):
    context.boot = get_boot()
    context.assets = get_build_assets()
    return context

def get_build_assets():
    manifest_path = frappe.get_site_path("public", "frontend", ".vite", "manifest.json")
    # try typical vite 5+ location first, then root
    if not os.path.exists(manifest_path):
        manifest_path = frappe.get_site_path("public", "frontend", "manifest.json")
    
    assets = {"js": "", "css": ""}
    
    if os.path.exists(manifest_path):
        with open(manifest_path, "r") as f:
            manifest = json.load(f)
            # Find the entry point (index.html)
            for file, data in manifest.items():
                if data.get("isEntry"):
                    assets["js"] = f"/assets/learn_vue/frontend/{data['file']}"
                    if data.get("css"):
                        assets["css"] = f"/assets/learn_vue/frontend/{data['css'][0]}"
                    break
    return assets

def get_boot():
    return frappe._dict({
        "site_name": frappe.local.site,
        "frappe_version": frappe.__version__,
        "csrf_token": frappe.sessions.get_csrf_token(),
        "sysdefaults": frappe.defaults.get_defaults(),
        "timezone": {
            "system": get_system_timezone(),
            "user": frappe.db.get_value("User", frappe.session.user, "time_zone") or get_system_timezone()
        }
    })
