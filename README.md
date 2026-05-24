# rrhh_seleccion

App Frappe para **Selección y ciclo de vida organizacional del trabajador** (preingreso e ingreso), extiende [Frappe HR](https://github.com/frappe/hrms) sin modificar su código.

## Contenido

- **Postulacion**: pipeline de estados y decisión final enlazada a `Job Applicant`.
- **Documento Postulante** (tabla hija): radicación y validación documental.
- **Historial Proceso** (tabla hija): trazabilidad RN-10 / RF-18.
- **Evaluacion Ocupacional**, **Induccion Organizacional**, **Induccion Funcional**, **Entrega Dotacion EPP**.
- **Portal** `/seleccion` y API pública `consultar_estado`.
- **Hooks** sobre `Job Applicant` (duplicados RN-01 cuando exista `Postulacion`).

## Instalación

En un bench con HRMS instalado:

```bash
bench get-app /path/to/rrhh_seleccion
bench --site <sitio> install-app rrhh_seleccion
bench --site <sitio> migrate
```

Con **frappe_docker**: la imagen layered copia esta carpeta a `apps/rrhh_seleccion` durante el build (ver `images/layered/Containerfile`).

## Roles (después de install)

- `RRHH_Gestion`, `RRHH_Revision`, `RRHH_Contratacion`, `RRHH_Induccion` — asignar permisos según política del cliente.

## Documentación del proyecto

En el repo `frappe_docker`:

- Índice RRHH: [docs/rrhh/README.md](../../docs/rrhh/README.md)
- Extensión vs funcionalidades nuevas: [docs/rrhh/organizacion.md](../../docs/rrhh/organizacion.md)
- RFT: [docs/rrhh/producto/ciclo-vida-rft.md](../../docs/rrhh/producto/ciclo-vida-rft.md)
- Criterios UAT: [docs/rrhh/producto/criterios-aceptacion.md](../../docs/rrhh/producto/criterios-aceptacion.md)
- Backlog de features: [docs/rrhh/producto/backlog-funcionalidades.md](../../docs/rrhh/producto/backlog-funcionalidades.md)
