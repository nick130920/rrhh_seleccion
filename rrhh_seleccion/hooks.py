app_name = "rrhh_seleccion"
app_title = "Selección y Preingreso"
app_publisher = "Cliente"
app_description = "Gestión del ciclo de vida organizacional del trabajador (extensión HRMS)"
app_email = "support@example.com"
app_license = "MIT"
app_version = "0.1.0"

doc_events = {
	"Job Applicant": {
		"validate": "rrhh_seleccion.events.job_applicant.validate_duplicate_active_application",
	},
	"Postulacion": {
		"before_save": "rrhh_seleccion.events.postulacion.append_historial_on_state_change",
	},
	"Induccion Funcional": {
		"validate": "rrhh_seleccion.events.induccion_funcional.validate_practical_phase_requires_epp",
	},
}

app_include_css = "/assets/rrhh_seleccion/css/rrhh_seleccion.css"

# Ruta por defecto de la app en Desk (boot usa `app_home` para `app_route`, no el campo `route` del dict).
app_home = "/desk/seleccion-preingreso"

# Mosaico / icono de app: `add_to_apps_screen` + `app_home` (como HRMS: app_home + add_to_apps_screen).
add_to_apps_screen = [
	{
		"name": "rrhh_seleccion",
		"logo": "/assets/rrhh_seleccion/images/seleccion-app.svg",
		"title": "Selección y Preingreso",
		"route": "/desk/seleccion-preingreso",
	}
]

after_install = "rrhh_seleccion.setup.after_install.create_roles"

website_route_rules = []
