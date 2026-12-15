import os
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "agent"))
from app import fazer_login


class FazerLoginTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.original_cwd = os.getcwd()
        os.chdir(self.temp_dir.name)
        with sqlite3.connect("banco_de_dados.db") as conexao:
            conexao.execute(
                "CREATE TABLE usuarios (username TEXT, password TEXT)"
            )
            conexao.execute(
                "INSERT INTO usuarios (username, password) VALUES (?, ?)",
                ("aluna", "senha-segura"),
            )

    def tearDown(self):
        os.chdir(self.original_cwd)
        self.temp_dir.cleanup()

    def test_credenciais_validas_permitem_acesso(self):
        self.assertEqual(
            fazer_login("aluna", "senha-segura"), "Acesso Permitido!"
        )

    def test_senha_incorreta_nega_acesso(self):
        self.assertEqual(fazer_login("aluna", "incorreta"), "Acesso Negado!")

    def test_entrada_com_sintaxe_sql_nao_burla_autenticacao(self):
        self.assertEqual(
            fazer_login("' OR 1=1 --", "qualquer"), "Acesso Negado!"
        )

    def test_entrada_com_sintaxe_sql_na_senha_nao_burla_autenticacao(self):
        self.assertEqual(
            fazer_login("aluna", "' OR 1=1 --"), "Acesso Negado!"
        )

    def test_entradas_que_nao_sao_texto_negam_acesso(self):
        self.assertEqual(fazer_login(None, "senha-segura"), "Acesso Negado!")


if __name__ == "__main__":
    unittest.main()
