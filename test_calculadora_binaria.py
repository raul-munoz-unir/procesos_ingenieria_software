import pytest

from CalculadoraBinaria import CalculadoraBinaria

# Límites de un entero de 32 bits con signo
MAXIMO = 2**31 - 1  #  2147483647
MINIMO = -(2**31)  # -2147483648


@pytest.fixture
def calc():
    """ instancia disponible en cada test """
    return CalculadoraBinaria()


def test_sumar_positivos(calc):
    assert calc.sumar(5, 3) == 8


def test_sumar_negativos(calc):
    assert calc.sumar(-5, -3) == -8


def test_sumar_positivo_y_negativo(calc):
    assert calc.sumar(5, -3) == 2


def test_sumar_cero(calc):
    assert calc.sumar(7, 0) == 7


def test_sumar_desbordamiento(calc):
    # Al pasar del máximo, da la vuelta al mínimo (como en un procesador de 32 bits)
    assert calc.sumar(MAXIMO, 1) == MINIMO


# ---------- negar ----------


def test_negar_positivo(calc):
    assert calc.negar(5) == -5


def test_negar_negativo(calc):
    assert calc.negar(-5) == 5


def test_negar_cero(calc):
    assert calc.negar(0) == 0


def test_negar_minimo(calc):
    # +2147483648 no cabe en 32 bits, así que el mínimo se queda igual
    assert calc.negar(MINIMO) == MINIMO


# ---------- restar ----------


def test_restar_positivos(calc):
    assert calc.restar(6, 3) == 3


def test_restar_resultado_negativo(calc):
    assert calc.restar(3, 6) == -3


def test_restar_negativo(calc):
    assert calc.restar(5, -3) == 8


def test_restar_desbordamiento(calc):
    assert calc.restar(MINIMO, 1) == MAXIMO


# ---------- multiplicar ----------


def test_multiplicar_positivos(calc):
    assert calc.multiplicar(5, 3) == 15


def test_multiplicar_por_cero(calc):
    assert calc.multiplicar(5, 0) == 0


def test_multiplicar_por_negativo(calc):
    assert calc.multiplicar(5, -3) == -15


def test_multiplicar_negativos(calc):
    assert calc.multiplicar(-5, -3) == 15


def test_multiplicar_desbordamiento(calc):
    # 65536 * 65536 = 2**32, que necesita 33 bits: los 32 bits bajos son 0
    assert calc.multiplicar(65536, 65536) == 0


# ---------- dividir (cociente, resto), truncando hacia cero ----------


def test_dividir_exacta(calc):
    assert calc.dividir(6, 3) == (2, 0)


def test_dividir_con_resto(calc):
    assert calc.dividir(7, 2) == (3, 1)


def test_dividir_dividendo_negativo(calc):
    # Trunca hacia cero: -3 (no -4 como haría divmod de Python)
    assert calc.dividir(-7, 2) == (-3, -1)


def test_dividir_divisor_negativo(calc):
    assert calc.dividir(7, -2) == (-3, 1)


def test_dividir_ambos_negativos(calc):
    assert calc.dividir(-7, -2) == (3, -1)


def test_dividir_entre_cero(calc):
    with pytest.raises(ZeroDivisionError):
        calc.dividir(5, 0)
