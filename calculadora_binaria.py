"""
clase genérica para calculadora binaria
"""


class CalculadoraBinaria:
    """Aritmética entera de 32 bits con signo, solo con operadores de bits."""
    MASCARA = 0xFFFFFFFF    # 32 bits a 1
    BIT_SIGNO = 0x80000000  # bit más significativo

    def _con_signo(self, x):
        """Interpreta los 32 bits bajos de x en complemento a dos."""
        x &= self.MASCARA
        return ~(x ^ self.MASCARA) if x & self.BIT_SIGNO else x

    def sumar(self, a, b):
        a &= self.MASCARA
        b &= self.MASCARA
        while b:
            acarreo = ((a & b) << 1) & self.MASCARA
            a ^= b
            b = acarreo
        return self._con_signo(a)

    def negar(self, a):
        return self.sumar(~a, 1)          # complemento a dos

    def restar(self, a, b):
        return self.sumar(a, self.negar(b))

    def multiplicar(self, a, b):
        a &= self.MASCARA
        b &= self.MASCARA
        resultado = 0
        while b:
            if b & 1:
                resultado = self.sumar(resultado, a)
            a = (a << 1) & self.MASCARA   # a * 2
            b >>= 1                       # b // 2
        return resultado

    def dividir(self, a, b):
        """Devuelve (cociente, resto), truncando hacia cero."""
        a, b = self._con_signo(a), self._con_signo(b)
        if b == 0:
            raise ZeroDivisionError("No se puede dividir entre cero")

        # 1. Guardar los signos (bit 31) y trabajar con valores absolutos.
        #    Se enmascaran porque negar(MINIMO) sigue siendo negativo:
        #    con la máscara se convierte en 2**31 sin signo.
        a_negativo = a & self.BIT_SIGNO
        b_negativo = b & self.BIT_SIGNO
        if a_negativo:
            a = self.negar(a)
        if b_negativo:
            b = self.negar(b)
        a &= self.MASCARA
        b &= self.MASCARA

        # 2. División larga binaria: se baja un bit del dividendo cada vez,
        #    desde el más significativo. Si el divisor "cabe" en el resto,
        #    se resta y se escribe un 1 en esa posición del cociente.
        cociente = 0
        resto = 0
        for i in range(31, -1, -1):
            resto = (resto << 1) | ((a >> i) & 1)   # bajar el bit i
            if resto >= b:
                resto = self.restar(resto, b) & self.MASCARA
                cociente |= 1 << i                  # escribir un 1

        # 3. Recolocar los signos (truncando hacia cero):
        #    el cociente es negativo si los signos son distintos,
        #    y el resto lleva el signo del dividendo.
        if a_negativo ^ b_negativo:
            cociente = self.negar(cociente)
        if a_negativo:
            resto = self.negar(resto)
        return self._con_signo(cociente), self._con_signo(resto)
