import unittest
from calculadora_binaria import CalculadoraBinaria

# Límites de un entero de 32 bits con signo
MAXIMO = 2**31 - 1  # 2147483647
MINIMO = -(2**31)  # -2147483648


class BaseCalculadora(unittest.TestCase):
    """Base común: crea una calculadora nueva antes de cada test."""

    def setUp(self):
        self.calc = CalculadoraBinaria()


class TestSumar(BaseCalculadora):
    """Pruebas de la suma."""

    def test_sumar_positivos(self):
        self.assertEqual(self.calc.sumar(5, 3), 8)

    def test_sumar_negativos(self):
        self.assertEqual(self.calc.sumar(-5, -3), -8)

    def test_sumar_positivo_y_negativo(self):
        self.assertEqual(self.calc.sumar(5, -3), 2)

    def test_sumar_cero(self):
        self.assertEqual(self.calc.sumar(7, 0), 7)

    def test_sumar_desbordamiento(self):
        # Al pasar del máximo, da la vuelta al mínimo (como en un procesador de 32 bits)
        self.assertEqual(self.calc.sumar(MAXIMO, 1), MINIMO)


class TestNegar(BaseCalculadora):
    """Pruebas del cambio de signo."""

    def test_negar_positivo(self):
        self.assertEqual(self.calc.negar(5), -5)

    def test_negar_negativo(self):
        self.assertEqual(self.calc.negar(-5), 5)

    def test_negar_cero(self):
        self.assertEqual(self.calc.negar(0), 0)

    def test_negar_dos_veces(self):
        # Negar dos veces debe devolver el número original
        self.assertEqual(self.calc.negar(self.calc.negar(123)), 123)
    
    def test_negar_minimo(self):
        # +2147483648 no cabe en 32 bits, así que el mínimo se queda igual
        self.assertEqual(self.calc.negar(MINIMO), MINIMO)


class TestRestar(BaseCalculadora):
    """Pruebas de la resta."""

    def test_restar_positivos(self):
        self.assertEqual(self.calc.restar(6, 3), 3)

    def test_restar_resultado_negativo(self):
        self.assertEqual(self.calc.restar(3, 6), -3)

    def test_restar_negativo(self):
        self.assertEqual(self.calc.restar(5, -3), 8)

    def test_restar_desbordamiento(self):
        self.assertEqual(self.calc.restar(MINIMO, 1), MAXIMO)
    
    def test_restar_cero(self):
        # Se añade test de restar 0
        self.assertEqual(self.calc.restar(10, 0), 10)

    def test_restar_mismo_numero(self):
        # Se añade test de restar mismo número
        self.assertEqual(self.calc.restar(123, 123), 0)

class TestMultiplicar(BaseCalculadora):
    """Pruebas de la multiplicación."""

    def test_multiplicar_positivos(self):
        self.assertEqual(self.calc.multiplicar(5, 3), 15)

    def test_multiplicar_por_cero(self):
        self.assertEqual(self.calc.multiplicar(5, 0), 0)

    def test_multiplicar_por_negativo(self):
        self.assertEqual(self.calc.multiplicar(5, -3), -15)

    def test_multiplicar_negativos(self):
        self.assertEqual(self.calc.multiplicar(-5, -3), 15)

    def test_multiplicar_desbordamiento(self):
        # 65536 * 65536 = 2**32, que necesita 33 bits: los 32 bits bajos son 0
        self.assertEqual(self.calc.multiplicar(65536, 65536), 0)

    def test_multiplicar_por_uno(self):
        self.assertEqual(self.calc.multiplicar(123, 1), 123)

    def test_multiplicar_por_menos_uno(self):
        self.assertEqual(self.calc.multiplicar(123, -1), -123)
        
class TestDividir(BaseCalculadora):
    """Pruebas de la división (cociente, resto), truncando hacia cero."""

    def test_dividir_exacta(self):
        self.assertEqual(self.calc.dividir(6, 3), (2, 0))

    def test_dividir_con_resto(self):
        self.assertEqual(self.calc.dividir(7, 2), (3, 1))

    def test_dividir_dividendo_negativo(self):
        # Trunca hacia cero: -3 (no -4 como haría divmod de Python)
        self.assertEqual(self.calc.dividir(-7, 2), (-3, -1))

    def test_dividir_divisor_negativo(self):
        self.assertEqual(self.calc.dividir(7, -2), (-3, 1))

    def test_dividir_ambos_negativos(self):
        self.assertEqual(self.calc.dividir(-7, -2), (3, -1))

    def test_dividir_entre_cero(self):
        with self.assertRaises(ZeroDivisionError):
            self.calc.dividir(5, 0)
