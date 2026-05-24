import frappe
from frappe.core.doctype.doctype.doctype import validate_permissions_for_doctype
from frappe.desk.doctype.desktop_icon.desktop_icon import (
	clear_desktop_icons_cache,
	create_desktop_icons_from_installed_apps,
)
from frappe.permissions import add_permission, update_permission_property


ROLES_RRHH = (
	"RRHH_Gestion",
	"RRHH_Revision",
	"RRHH_Contratacion",
	"RRHH_Induccion",
)

DOCTYPES_PERM = (
	"Postulacion",
	"Evaluacion Ocupacional",
	"Induccion Organizacional",
	"Induccion Funcional",
	"Entrega Dotacion EPP",
)

_PERMLEVEL = 0
_IF_OWNER = 0

# Permisos base RFT (Custom DocPerm; no requiere developer_mode ni guardar DocType).
_PTYPE_VALUES = (
	("read", 1),
	("write", 1),
	("create", 1),
	("delete", 0),
	("submit", 0),
	("cancel", 0),
	("amend", 0),
	("export", 1),
	("print", 1),
	("email", 1),
	("report", 1),
	("share", 1),
)


def _ensure_custom_role_perm(doctype: str, role: str) -> None:
	filters = {
		"parent": doctype,
		"role": role,
		"permlevel": _PERMLEVEL,
		"if_owner": _IF_OWNER,
	}
	if not frappe.db.exists("Custom DocPerm", filters):
		add_permission(doctype, role, permlevel=_PERMLEVEL, ptype="read")

	for ptype, value in _PTYPE_VALUES:
		update_permission_property(
			doctype,
			role,
			_PERMLEVEL,
			ptype,
			value,
			validate=False,
			if_owner=_IF_OWNER,
		)


def create_roles():
	"""Roles RFT (idempotente) + permisos en Custom DocPerm para DocTypes estándar."""
	for role in ROLES_RRHH:
		if not frappe.db.exists("Role", role):
			doc = frappe.get_doc(
				{
					"doctype": "Role",
					"role_name": role,
					"desk_access": 1,
				}
			)
			doc.insert(ignore_permissions=True)

	for doctype in DOCTYPES_PERM:
		if not frappe.db.exists("DocType", doctype):
			continue
		for role in ROLES_RRHH:
			_ensure_custom_role_perm(doctype, role)
		validate_permissions_for_doctype(doctype)

	# Icono de app en el mosaico Desk (Desktop Icon); sin esto el hook solo no basta en sitios ya creados.
	create_desktop_icons_from_installed_apps()
	clear_desktop_icons_cache()

	frappe.db.commit()
