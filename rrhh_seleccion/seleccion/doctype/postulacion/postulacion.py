import frappe
from frappe.model.document import Document


class Postulacion(Document):
	def validate(self):
		self._validate_duplicate_active()

	def _validate_duplicate_active(self):
		active_states = [
			"submitted",
			"document_review",
			"interview",
			"occupational_exam",
			"selected",
		]
		filters = {
			"job_opening": self.job_opening,
			"numero_documento": self.numero_documento,
			"proceso_estado": ["in", active_states],
		}
		if self.name:
			filters["name"] = ["!=", self.name]
		others = frappe.get_all("Postulacion", filters=filters, pluck="name", limit=1)
		if others:
			frappe.throw(
				frappe._(
					"Ya existe una postulación activa (SEL) para esta vacante con el mismo número de documento."
				),
				title=frappe._("Duplicado"),
			)
