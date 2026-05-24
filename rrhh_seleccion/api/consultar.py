import frappe
from frappe import _


@frappe.whitelist(allow_guest=True)
def consultar_estado(codigo_seguimiento=None, documento_identidad=None):
	"""
	CA-CONS: consulta pública por código SEL- o por documento (última postulación activa).
	No expone observaciones internas de documentos.
	"""
	codigo_seguimiento = codigo_seguimiento or frappe.form_dict.get("codigo_seguimiento")
	documento_identidad = documento_identidad or frappe.form_dict.get("documento_identidad")
	if not codigo_seguimiento and not documento_identidad:
		frappe.throw(_("Indique código de seguimiento o número de documento."), frappe.ValidationError)

	filters = {}
	if codigo_seguimiento:
		filters["name"] = codigo_seguimiento.strip()
	else:
		filters["numero_documento"] = documento_identidad.strip()

	rows = frappe.get_all(
		"Postulacion",
		filters=filters,
		fields=["name", "proceso_estado", "job_opening", "decision_final"],
		order_by="modified desc",
		limit_page_length=5,
	)
	if not rows:
		return {"ok": False, "message": _("No se encontró la postulación.")}

	# Si consulta por documento y hay varias, devolver la más reciente y avisar
	main = rows[0]
	docs = []
	if frappe.db.exists("Postulacion", main.name):
		p = frappe.get_doc("Postulacion", main.name)
		for d in p.get("documentos") or []:
			docs.append(
				{
					"tipo": d.tipo_documento,
					"estado": d.estado,
					"observacion_candidato": d.observacion_candidato or "",
				}
			)

	return {
		"ok": True,
		"codigo": main.name,
		"estado_proceso": main.proceso_estado,
		"job_opening": main.job_opening,
		"decision_final": main.decision_final,
		"documentos": docs,
		"advertencia": len(rows) > 1 and not codigo_seguimiento,
	}
