import unittest
from CalculadoraBinaria import CalculadoraBinaria

# Límites de un entero de 32 bits con signo
MAXIMO = 2**31 - 1  #  2147483647
MINIMO = -(2**31)  # -2147483648


class TestCalculadora(unittest.TestCase):
    def setUp(self):
        self.calc = CalculadoraBinaria()
    def test_sumar_positivos(self):
        assert self.calc.sumar(5, 3) == 8
    
    
    def test_sumar_negativos(self):
        assert self.calc.sumar(-5, -3) == -8
    
    
    def test_sumar_positivo_y_negativo(self):
        assert self.calc.sumar(5, -3) == 2
    
    
    def test_sumar_cero(self):
        assert self.calc.sumar(7, 0) == 7
    
    
    def test_sumar_desbordamiento(self):
        # Al pasar del máximo, da la vuelta al mínimo (como en un procesador de 32 bits)
        assert self.calc.sumar(MAXIMO, 1) == MINIMO
    
    def test_negar_positivo(self):
        assert self.calc.negar(5) == -5
    
    
    def test_negar_negativo(self):
        assert self.calc.negar(-5) == 5
    
    
    def test_negar_cero(self):
        assert self.calc.negar(0) == 0
    
    
    def test_negar_minimo(self):
        # +2147483648 no cabe en 32 bits, así que el mínimo se queda igual
        assert self.calc.negar(MINIMO) == MINIMO
    
    
    def test_restar_positivos(self):
        assert self.calc.restar(6, 3) == 3
    
    
    def test_restar_resultado_negativo(self):
        assert self.calc.restar(3, 6) == -3
    
    
    def test_restar_negativo(self):
        assert self.calc.restar(5, -3) == 8
    
    
    def test_restar_desbordamiento(self):
        assert self.calc.restar(MINIMO, 1) == MAXIMO
    
    
    # ---------- multiplicar ----------
    
    
    def test_multiplicar_positivos(self):
        assert self.calc.multiplicar(5, 3) == 15
    
    
    def test_multiplicar_por_cero(self):
        assert self.calc.multiplicar(5, 0) == 0
    
    
    def test_multiplicar_por_negativo(self):
        assert self.calc.multiplicar(5, -3) == -15
    
    
    def test_multiplicar_negativos(self):
        assert self.calc.multiplicar(-5, -3) == 15
    
    
    def test_multiplicar_desbordamiento(self):
        # 65536 * 65536 = 2**32, que necesita 33 bits: los 32 bits bajos son 0
        assert self.calc.multiplicar(65536, 65536) == 0
    
    
    # ---------- dividir (cociente, resto), truncando hacia cero ----------
    
    
    def test_dividir_exacta(self):
        assert self.calc.dividir(6, 3) == (2, 0)
    
    
    def test_dividir_con_resto(self):
        assert self.calc.dividir(7, 2) == (3, 1)
    
    
    def test_dividir_dividendo_negativo(self):
        # Trunca hacia cero: -3 (no -4 como haría divmod de Python)
        assert self.calc.dividir(-7, 2) == (-3, -1)
    
    
    def test_dividir_divisor_negativo(self):
        assert self.calc.dividir(7, -2) == (-3, 1)
    
    
    def test_dividir_ambos_negativos(self):
        assert self.calc.dividir(-7, -2) == (3, -1)
    
    
    def test_dividir_entre_cero(self):
        with self.assertRaises(ZeroDivisionError):
            self.calc.dividir(5, 0)
