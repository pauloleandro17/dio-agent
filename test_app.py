import unittest
from app_corrigido import login

class LoginTests(unittest.TestCase):
    def test_valido(self): self.assertTrue(login("aluno", "demo"))
    def test_invalido(self): self.assertFalse(login("aluno", "errada"))
    def test_apostrofo(self): self.assertFalse(login("O'Connor", "demo"))
    def test_vazio(self): self.assertFalse(login("", ""))

if __name__ == "__main__": unittest.main()
