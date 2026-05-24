import frappe


def validate_practical_phase_requires_epp(doc, method=None):
	"""RN-08 / CA-EPP-03: fase práctica solo si hay entrega EPP registrada."""
	if frappe.flags.in_install or frappe.flags.in_migrate:
		return
	if not doc.get("fase_practica_habilitada"):
		return
	if not doc.get("postulacion"):
		return
epp = frappe.db.exists(
		"Entrega Dotacion EPP",
		{"postulacion": doc.postulacion, "estado_entrega": "confirmed"},
	)
	if not epp:
		frappe.throw(
			frappe._(
				"No puede habilitar la fase práctica sin una Entrega de Dotación y EPP aprobada (enviada)."
			),
			title=frappe._("Falta entrega EPP"),
		)
