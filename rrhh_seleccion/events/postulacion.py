import frappe


def append_historial_on_state_change(doc, method=None):
	"""RN-10: registrar cambio de estado en tabla hijo historial."""
	if frappe.flags.in_install or frappe.flags.in_migrate:
		return
	if doc.is_new():
		return
	old = frappe.db.get_value("Postulacion", doc.name, "proceso_estado")
	if old is None:
		return
	if old == doc.proceso_estado:
		return
	doc.append(
		"historial",
		{
			"fecha": frappe.utils.now(),
			"usuario": frappe.session.user,
			"estado_anterior": old or "",
			"estado_nuevo": doc.proceso_estado,
			"comentario": frappe._("Cambio de estado del proceso"),
		},
	)
