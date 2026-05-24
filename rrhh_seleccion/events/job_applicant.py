import frappe


def validate_duplicate_active_application(doc, method=None):
	"""CA-DUP / RN-01: evitar dos Job Applicant activos misma vacante + mismo correo."""
	if frappe.flags.in_install or frappe.flags.in_migrate:
		return
	job_opening = doc.get("job_opening")
	email = (doc.get("email_id") or "").strip().lower()
	if not job_opening or not email:
		return
	inactive = ("Rejected", "Accepted", "Cancelled", "Closed")
	filters = {
		"job_opening": job_opening,
		"email_id": email,
		"name": ("!=", doc.name),
	}
	candidates = frappe.get_all("Job Applicant", filters=filters, pluck="name")
	for name in candidates:
		status = frappe.db.get_value("Job Applicant", name, "status") or ""
		if status not in inactive:
			frappe.throw(
				frappe._(
					"Ya existe una postulación activa para esta vacante con el mismo correo. "
					"Use otro correo o espere a que finalice el proceso anterior."
				),
				title=frappe._("Postulación duplicada"),
			)
