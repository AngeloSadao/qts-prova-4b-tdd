
import pytest

from app.biblioteca.emprestimo import calcular_multa_atraso

def test_devolucao_em_dia():
    assert calcular_multa_atraso(0) == 0.0

def test_atraso_negativo():
    assert calcular_multa_atraso(-2) == 0.0

def test_atraso_leve():
    assert calcular_multa_atraso(4) == 6.0

def test_limite_atraso_leve():
    assert calcular_multa_atraso(7) == 10.5

def test_inicio_atraso_prolongado():
    assert calcular_multa_atraso(8) == 29.0

def test_atraso_prolongado():
    assert calcular_multa_atraso(10) == 35.0


def test_desconto_professor():
    assert calcular_multa_atraso(4, "professor") == 3.0

def test_desconto_professor_atraso_prolongado():
    assert calcular_multa_atraso(10, "professor") == 17.5

def test_professor_com_espacos_e_maiusculas():
    assert calcular_multa_atraso(4, " Professor ") == 3.0

def test_professor_em_maiusculas():
    assert calcular_multa_atraso(4, "PROFESSOR") == 3.0

def test_desconto_funcionario():
    assert calcular_multa_atraso(10, "funcionario") == 28.0

def test_teto_maximo_multa():
    assert calcular_multa_atraso(25, "aluno") == 60.0
