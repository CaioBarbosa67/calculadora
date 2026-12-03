import unittest
from src.calculadora import (
    somar, subtrair, multiplicar, dividir, potencia, raiz, porcentagem
)


class TestCalculadora(unittest.TestCase):

    def test_somar(self):
        self.assertEqual(somar(2, 3), 5)

    def test_subtrair(self):
        self.assertEqual(subtrair(10, 4), 6)

    def test_multiplicar(self):
        self.assertEqual(multiplicar(3, 4), 12)

    def test_dividir(self):
        self.assertEqual(dividir(8, 2), 4)

    def test_dividir_por_zero(self):
        with self.assertRaises(ValueError):
            dividir(5, 0)

    def test_potencia(self):
        self.assertEqual(potencia(2, 3), 8)

    def test_raiz(self):
        self.assertEqual(raiz(9), 3)

    def test_raiz_de_numero_negativo(self):
        with self.assertRaises(ValueError):
            raiz(-1)

    def test_porcentagem(self):
        self.assertEqual(porcentagem(200, 10), 20)


if __name__ == "__main__":
    unittest.main()
