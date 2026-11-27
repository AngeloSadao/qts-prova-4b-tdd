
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
