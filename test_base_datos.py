import pytest
from base_datos import conectar, registrar, completar, listar, contar

@pytest.fixture
def db(tmp_path):
    conexion = conectar(tmp_path / "test.db")
    yield conexion
    conexion.close()

def test_registrar_devuelve_id(db):
    nuevo_id = registrar(db, "2210", "open safe", "Alta")
    assert nuevo_id == 1

def test_registrar_queda_pendiente(db):
    registrar(db, "1208", "Television not working")
    assert contar(db, "Pendiente") == 1
    filas = listar(db)
    assert filas[0][4] == "Normal"

def test_completar(db):
    registrar(db, "1608", "Toilet clogged", "Alta")
    assert completar(db, "1608") is True
    assert contar(db, "Completado") == 1

def test_completar_inexistente(db):
    assert completar(db, "9999") is False
