import unittest

import tresor


class TestTresor(unittest.TestCase):
    def setUp(self):
        self.mod = tresor
        self.msg = "Or rubis or Diamant épée or rubis"
        self.inventaire_attendu = {"or": 3, "rubis": 2, "diamant": 1, "épée": 1}
        self.valeur_attendue = 601
        self.stats_attendues = (7, 4, "or")

    def test_compter_objets(self):
        self.assertEqual(self.mod.compter_objets(self.msg), self.inventaire_attendu)
        self.assertEqual(self.mod.compter_objets("bronze ARGENT Bronze argent"), {"bronze": 2, "argent": 2})
        self.assertEqual(self.mod.compter_objets(""), {})

    def test_calculer_valeur(self):
        self.assertEqual(self.mod.calculer_valeur(self.inventaire_attendu), self.valeur_attendue)
        self.assertEqual(self.mod.calculer_valeur({"bronze": 2, "argent": 2}), 50)
        self.assertEqual(self.mod.calculer_valeur({"couronne": 3, "bouclier": 1}), 4)

    def test_statistiques_inventaire(self):
        self.assertEqual(self.mod.statistiques_inventaire(self.inventaire_attendu), self.stats_attendues)
        # Égalité : l'objet apparu en premier doit être retourné
        self.assertEqual(self.mod.statistiques_inventaire({"bronze": 2, "argent": 2}), (4, 2, "bronze"))
        self.assertEqual(self.mod.statistiques_inventaire({}), (0, 0, ""))


# Ce fichier vous permet de tester les trois premières fonctions
if __name__ == "__main__":
    unittest.main()
