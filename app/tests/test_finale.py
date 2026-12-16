"""N1 étape 8 : calcul de la finale — tableau des gains, multiplicateurs, sommes, conversion."""
import itertools, os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import finale as f

D = f.DEMI


def choix(*v):
    return dict(zip(D, v))


class TestTableauDesGains(unittest.TestCase):
    def test_3X_1Y(self):
        g = f.gains_manche(choix("X", "X", "X", "Y"))
        self.assertEqual(g, {"rouge1": -3000, "rouge2": -3000, "turquoise1": -3000, "turquoise2": 1000})

    def test_2X_2Y(self):
        g = f.gains_manche(choix("X", "Y", "X", "Y"))
        self.assertEqual(g, {"rouge1": -1000, "rouge2": 1000, "turquoise1": -1000, "turquoise2": 1000})

    def test_1X_3Y(self):
        g = f.gains_manche(choix("Y", "Y", "X", "Y"))
        self.assertEqual(g, {"rouge1": -1000, "rouge2": -1000, "turquoise1": 3000, "turquoise2": -1000})

    def test_4X(self):
        self.assertEqual(set(f.gains_manche(choix("X", "X", "X", "X")).values()), {-1000})

    def test_4Y(self):
        self.assertEqual(set(f.gains_manche(choix("Y", "Y", "Y", "Y")).values()), {1000})

    def test_les_16_combinaisons_suivent_le_tableau(self):
        attendu = {3: (-3000, 1000), 2: (-1000, 1000), 1: (3000, -1000), 4: (-1000, None), 0: (None, 1000)}
        for combo in itertools.product("XY", repeat=4):
            g = f.gains_manche(choix(*combo))
            nx = combo.count("X")
            gx, gy = attendu[nx]
            for d, c in zip(D, combo):
                self.assertEqual(g[d], gx if c == "X" else gy)

    def test_choix_incomplet_ou_invalide(self):
        with self.assertRaises(ValueError):
            f.gains_manche({"rouge1": "X"})
        with self.assertRaises(ValueError):
            f.gains_manche(choix("X", "X", "X", "Z"))


class TestMultiplicateurs(unittest.TestCase):
    def test_manches_5_8_10(self):
        self.assertEqual([f.multiplicateur(m) for m in range(1, 11)], [1, 1, 1, 1, 3, 1, 1, 5, 1, 10])

    def test_gains_et_pertes_multiplies(self):
        c = choix("X", "X", "X", "Y")                       # -3000 / +1000
        self.assertEqual(f.resultat_manche(c, 5)["rouge1"], -9000)       # x3
        self.assertEqual(f.resultat_manche(c, 8)["turquoise2"], 5000)    # x5
        self.assertEqual(f.resultat_manche(c, 10)["rouge2"], -30000)     # x10
        self.assertEqual(f.resultat_manche(c, 4)["rouge1"], -3000)

    def test_exemple_du_document(self):
        # x5 : +1 000 -> +5 000 ; -3 000 -> -15 000
        r = f.resultat_manche(choix("X", "X", "X", "Y"), 8)
        self.assertEqual((r["turquoise2"], r["rouge1"]), (5000, -15000))


class TestTotauxEtConversion(unittest.TestCase):
    def partie_complete(self, c):
        return [f.resultat_manche(c, m) for m in range(1, 11)]

    def test_somme_par_equipe_mere(self):
        cumul = {"rouge1": 3000, "rouge2": -1000, "turquoise1": 5000, "turquoise2": 2000}
        self.assertEqual(f.total_meres(cumul), {"rouge": 2000, "turquoise": 7000})

    def test_dix_manches_4Y_donne_plus_20000_au_total_par_demi(self):
        cumul = f.cumul_demi(self.partie_complete(choix("Y", "Y", "Y", "Y")))
        # 7 manches simples (+1000) + 1000*3 + 1000*5 + 1000*10 = +25 000 par demi-équipe
        self.assertEqual(set(cumul.values()), {25000})
        self.assertEqual(f.total_meres(cumul), {"rouge": 50000, "turquoise": 50000})

    def test_dix_manches_4X_perd(self):
        cumul = f.cumul_demi(self.partie_complete(choix("X", "X", "X", "X")))
        self.assertEqual(set(cumul.values()), {-25000})

    def test_conversion_1_point_pour_1000_euros(self):
        self.assertEqual([f.en_points(x) for x in (0, 1000, 12000, -15000, 20000)], [0, 1, 12, -15, 20])

    def test_arrondi(self):
        self.assertEqual([f.en_points(x) for x in (400, 500, 1499, 1500, -400, -500, -1499, -1500)], [0, 1, 1, 2, 0, -1, -1, -2])

    def test_points_des_equipes_meres(self):
        cumul = {"rouge1": 8000, "rouge2": 4000, "turquoise1": -3000, "turquoise2": 1000}
        self.assertEqual(f.points_meres(cumul), {"rouge": 12, "turquoise": -2})

    def test_cumul_vide(self):
        self.assertEqual(f.points_meres(f.cumul_demi([])), {"rouge": 0, "turquoise": 0})

    def test_mere(self):
        self.assertEqual([f.mere(d) for d in D], ["rouge", "rouge", "turquoise", "turquoise"])


if __name__ == "__main__":
    unittest.main()
