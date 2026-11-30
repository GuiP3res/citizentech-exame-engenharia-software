import unittest
from app import risco,pagina
class TestMVP(unittest.TestCase):
 def test_painel(self): self.assertIn('Pinheiros',pagina())
 def test_consulta(self): self.assertIn('Alto (95/100)',pagina('Pinheiros'))
 def test_baixo(self): self.assertEqual(risco(29,0),('Baixo',29))
 def test_moderado(self): self.assertEqual(risco(30,0),('Moderado',30))
 def test_alto(self): self.assertEqual(risco(70,0),('Alto',70))
 def test_alerta(self): self.assertIn('Alerta simulado',pagina('Lapa','80','0'))
 def test_invalido(self): self.assertIn('Entrada inválida',pagina('Lapa','-1','0'))
 def test_sem_alerta(self): self.assertIn('Sem alerta alto',pagina('Lapa'))
if __name__=='__main__': unittest.main()
