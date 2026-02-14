from datetime import datetime

class SolicitudError(Exception):
    pass

ESTADOS_VALIDOS = ["Recibida", "En proceso", "Observada", "Finalizada"]

def crear_solicitud(usuario_autenticado, ciudadano, tipo, descripcion):
    if not usuario_autenticado:
        raise SolicitudError("Usuario no autenticado")

    if not ciudadano or not tipo or not descripcion:
        raise SolicitudError("Campos obligatorios incompletos")

    return {
        "ciudadano": ciudadano,
        "tipo": tipo,
        "descripcion": descripcion,
        "estado": "Recibida",
        "fecha_creacion": datetime.now()
    }

def cambiar_estado(usuario_rol, solicitud, nuevo_estado):
    if solicitud is None:
        raise SolicitudError("Solicitud no existe")

    if usuario_rol != "operador":
        raise SolicitudError("No tiene permisos")

    if nuevo_estado not in ESTADOS_VALIDOS:
        raise SolicitudError("Estado inválido")

    solicitud["estado"] = nuevo_estado
    return solicitud
