import pytest
from app.services import crear_solicitud, cambiar_estado, SolicitudError


# CASO DE USO 1
# Crear Solicitud

def test_crear_solicitud_exitosa():
    solicitud = crear_solicitud(
        usuario_autenticado=True,
        ciudadano="Juan Pérez",
        tipo="Permiso",
        descripcion="Solicitud de permiso comercial"
    )
    assert solicitud["estado"] == "Recibida"
    assert solicitud["ciudadano"] == "Juan Pérez"


def test_crear_solicitud_usuario_no_autenticado():
    with pytest.raises(SolicitudError):
        crear_solicitud(
            usuario_autenticado=False,
            ciudadano="Juan Pérez",
            tipo="Permiso",
            descripcion="Solicitud de permiso"
        )


def test_crear_solicitud_campos_incompletos():
    with pytest.raises(SolicitudError):
        crear_solicitud(
            usuario_autenticado=True,
            ciudadano="",
            tipo="Permiso",
            descripcion=""
        )


# CASO DE USO 2
# Cambio de Estado

def test_cambiar_estado_exitoso():
    solicitud = {
        "estado": "Recibida"
    }

    resultado = cambiar_estado(
        usuario_rol="operador",
        solicitud=solicitud,
        nuevo_estado="En proceso"
    )

    assert resultado["estado"] == "En proceso"


def test_cambiar_estado_sin_permiso():
    solicitud = {
        "estado": "Recibida"
    }

    with pytest.raises(SolicitudError):
        cambiar_estado(
            usuario_rol="usuario",
            solicitud=solicitud,
            nuevo_estado="En proceso"
        )


def test_cambiar_estado_invalido():
    solicitud = {
        "estado": "Recibida"
    }

    with pytest.raises(SolicitudError):
        cambiar_estado(
            usuario_rol="operador",
            solicitud=solicitud,
            nuevo_estado="Cancelada"
        )
