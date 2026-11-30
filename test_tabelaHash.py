import unittest
from tabelaHash import TabelaHashSondagemLinear
from tabelaHash import MarcadorRemovido

# Conjunto de testes automatizados desenvolvidos a partir
# dos casos de teste documentados em "/TestesFuncionais.pdf"
# para a atividade descrita em "documents/teste_funcional.pdf"

class TesteTabelaHash(unittest.TestCase):

    def test_capacidade_negativa_levanta_AssertionError(self):
        with self.assertRaises(AssertionError):
            TabelaHashSondagemLinear(-1)

    def test_capacidade_zero_levanta_AssertionError(self):
        with self.assertRaises(AssertionError):
            TabelaHashSondagemLinear(0)

    def test_capacidade_bool_levanta_AssertionError(self):
        with self.assertRaises(AssertionError):
            TabelaHashSondagemLinear(False)

    def test_capacidade_inteiro_positivo_cria_tabela_vazia_capacidade_especificada(self):
        tabela = TabelaHashSondagemLinear(20)
        self.assertEqual(tabela.capacidade, 20)
        self.assertEqual(tabela.quantidade, 0)

    def test_capacidade_padrao_cria_tabela_vazia_capacidade_11(self):
        tabela = TabelaHashSondagemLinear()
        self.assertEqual(tabela.capacidade, 11)
        self.assertEqual(tabela.quantidade, 0)

class TesteValidarChave(unittest.TestCase):
    def setUp(self):
        self.tabela = TabelaHashSondagemLinear()
    
    def test_chave_bool_levanta_AssertionError(self):
        with self.assertRaises(AssertionError):
            self.tabela._validar_chave(True)

        with self.assertRaises(AssertionError):
            self.tabela._validar_chave(False)

    def test_chave_numerica_negativa_levanta_AssertionError(self):
        with self.assertRaises(AssertionError):
            self.tabela._validar_chave(-1)

        with self.assertRaises(AssertionError):
            self.tabela._validar_chave(-0.01)

    def test_chave_string_longa_levanta_AssertionError(self):
        with self.assertRaises(AssertionError):
            self.tabela._validar_chave("sou_uma_string_com_mais_de_dezesseis_caracteres")
        
        with self.assertRaises(AssertionError):
            self.tabela._validar_chave("string_com_17char")

    def test_chave_string_char_notASCII_levanta_AssertionError(self):
        with self.assertRaises(AssertionError):
            self.tabela._validar_chave("ĉhäŕ💘💘")

class TesteFuncaoHash(unittest.TestCase):

    def setUp(self):
        self.tabela = TabelaHashSondagemLinear(10)

    def test_inteiro_menor_que_capacidade_retorna_inteiro(self):
        self.assertEqual(self.tabela.funcao_hash(9), 9)

    def test_inteiro_maior_que_capacidade_retorna_modulo(self):
        self.assertEqual(self.tabela.funcao_hash(12), 12%self.tabela.capacidade)

    def test_string_retorna_soma_unicode(self):
        self.assertEqual(self.tabela.funcao_hash("oi"), (ord("o") + ord("i"))%self.tabela.capacidade)

    def test_float_retorna_soma_unicode(self):
        self.assertEqual(self.tabela.funcao_hash(5.5), (ord("5") + ord(".") + ord("5"))%self.tabela.capacidade)

    def test_integracao_validar_chave_recusa_chave_invalida(self):
        with self.assertRaises(AssertionError):
            self.tabela.funcao_hash(-10)

class TesteProcurarPosicao(unittest.TestCase):
    def setUp(self):
        self.tabelaHash = TabelaHashSondagemLinear(5)
        self.tabelaHash.inserir(4, "ola!")

    def test_chave_armazenada_sem_insercao_retorna_indice(self):
        pos = self.tabelaHash.funcao_hash(4)
        self.assertEqual(self.tabelaHash._procurar_posicao(4, False), pos)

    def test_chave_inexistente_sem_insercao_retorna_none(self):
        self.assertEqual(self.tabelaHash._procurar_posicao(2, False), None)

    def test_chave_armazenada_com_insercao_retorna_indice(self):
        pos = self.tabelaHash.funcao_hash(4)
        self.assertEqual(self.tabelaHash._procurar_posicao(4, True), pos)

    def test_chave_inexistente_com_insercao_retorna_melhor_pos(self):
        pos = self.tabelaHash.funcao_hash(2)
        self.assertEqual(self.tabelaHash._procurar_posicao(2, True), pos)

        #com colisao
        pos = (self.tabelaHash.funcao_hash(9) + 1)% self.tabelaHash.capacidade
        self.assertEqual(self.tabelaHash._procurar_posicao(9, True), pos)

    def test_chave_inexistente_com_insercao_tabela_cheia_retorna_none(self):
        self.tabelaHash.inserir(0, "preenchendo tabela..")
        self.tabelaHash.inserir(1, "preenchendo tabela..")
        self.tabelaHash.inserir(2, "preenchendo tabela..")
        self.tabelaHash.inserir(3, "preenchendo tabela..")

        self.assertEqual(self.tabelaHash._procurar_posicao(5), None)

class TesteInserir(unittest.TestCase):
    def setUp(self):
        self.tabelaHash = TabelaHashSondagemLinear(10)

    def test_chave_inedita_consegue_inserir(self):
        self.tabelaHash.inserir(15, "oie!")
        pos = self.tabelaHash.funcao_hash(15)
        self.assertEqual(self.tabelaHash.tabela[pos], (15, "oie!"))
        self.assertEqual(self.tabelaHash.quantidade, 1)

    def test_chave_repetida_atualiza_valor(self):
        self.tabelaHash.inserir(15, "oie!")
        pos = self.tabelaHash.funcao_hash(15)
        self.assertEqual(self.tabelaHash.tabela[pos], (15, "oie!"))
        self.tabelaHash.inserir(15, "tchauu!")
        self.assertEqual(self.tabelaHash.tabela[pos], (15, "tchauu!"))
        self.assertEqual(self.tabelaHash.quantidade, 1)

    def test_tabela_cheia_levanta_OverflowError(self):
        self.tabelaHash.inserir(1, "um")
        self.tabelaHash.inserir(2, "dois")
        self.tabelaHash.inserir(3, "tres")
        self.tabelaHash.inserir(4, "quatro")
        self.tabelaHash.inserir(5, "cinco")
        self.tabelaHash.inserir(6, "seis")
        self.tabelaHash.inserir(7, "sete")
        self.tabelaHash.inserir(8, "oito")
        self.tabelaHash.inserir(9, "nove")
        self.tabelaHash.inserir(10, "dez")

        self.assertEqual(self.tabelaHash.quantidade, 10)
        with self.assertRaises(OverflowError):
            self.tabelaHash.inserir(11, "overflow!!")
    
    def test_colisao_insere_na_melhor_posicao(self):
        self.tabelaHash.inserir(1, "um")
        self.tabelaHash.inserir(11, "colisao!!")

        pos = (self.tabelaHash.funcao_hash(11) + 1) % self.tabelaHash.capacidade
        self.assertEqual(self.tabelaHash.tabela[pos], (11, "colisao!!"))
        self.assertEqual(self.tabelaHash.quantidade, 2)


class TesteBuscar(unittest.TestCase):
    def setUp(self):
        self.tabelaHash = TabelaHashSondagemLinear()
        self.tabelaHash.inserir(5, "ola =)")
        
    def test_chave_armazenada_retorna_valor(self):
        self.assertEqual(self.tabelaHash.buscar(5), "ola =)")

    # def test_chave_removida_levanta_keyerror(self):
    #     self.tabelaHash.remover(5)
        
    #     with self.assertRaises(KeyError):
    #         self.tabelaHash.buscar(5)

    def test_chave_nao_existe_levanta_keyerror(self):
        with self.assertRaises(KeyError):
            self.tabelaHash.buscar(6)

class TesteRemover(unittest.TestCase):
    def setUp(self):
        self.tabelaHash = TabelaHashSondagemLinear()
        self.tabelaHash.inserir(5, "ola =)")

    def test_chave_armazenada_marca_logicamente_removida(self):
        self.tabelaHash.remover(5)

        self.assertEqual(self.tabelaHash.tabela[5], "MarcadorRemovido")
        self.assertEqual(self.tabelaHash.quantidade, 0)

    def chave_removida_levanta_assertionerror(self):
        self.tabelaHash.remover(5)
        self.assertEqual(self.tabelaHash.quantidade, 0)

        with self.assertRaises(AssertionError):
            self.tabelaHash.remover(5)

    def test_chave_nao_existe_levanta_keyerror(self):
        with self.assertRaises(KeyError):
            self.tabelaHash.remover(6)

class TesteContem(unittest.TestCase):
    def setUp(self):
        self.tabelaHash = TabelaHashSondagemLinear()
        self.tabelaHash.inserir("chave", "opa!")

    def test_chave_armazenada_retorna_true(self):
        self.assertEqual(self.tabelaHash.contem("chave"), True)

    def test_chave_removida_retorna_false(self):
        self.tabelaHash.remover("chave")
        self.assertEqual(self.tabelaHash.contem("chave"), False)

    def test_chave_nao_existe_retorna_false(self):
        self.assertEqual(self.tabelaHash.contem("nao"), False)

class TesteContemValor(unittest.TestCase):
    def setUp(self):
        self.tabelaHash = TabelaHashSondagemLinear()
        self.tabelaHash.inserir("oi", "achou!")

    def test_valor_armazenado_retorna_true(self):
        self.assertEqual(self.tabelaHash.contem_valor("achou!"), True)

    def test_valor_repetido_retorna_true(self):
        self.tabelaHash.inserir("dois", "achou!")
        self.assertEqual(self.tabelaHash.contem_valor("achou!"), True)

    def test_valor_nao_existe_retorna_false(self):
        self.assertEqual(self.tabelaHash.contem_valor("nao existo!"), False)

class TesteChaves(unittest.TestCase):
    def setUp(self):
        self.tabelaHash = TabelaHashSondagemLinear()

    def test_tabela_ocupada_retorna_chaves(self):
        self.tabelaHash.inserir(2, "valor")
        self.tabelaHash.inserir(3, "valor")
        self.tabelaHash.inserir(5.6, "valor")
        self.tabelaHash.inserir("um", "valor")

        self.assertCountEqual(self.tabelaHash.chaves(), [2, 3, 5.6, "um"])

    def test_tabela_vazia_retorna_lista_vazia(self):
        self.assertListEqual(self.tabelaHash.chaves(), [])

class TesteValores(unittest.TestCase):
    def setUp(self):
        self.tabelaHash = TabelaHashSondagemLinear()

    def test_tabela_ocupada_retorna_valores(self):
        self.tabelaHash.inserir(1, "ola!")
        self.tabelaHash.inserir(0, True)
        self.tabelaHash.inserir(3, 920)
        self.tabelaHash.inserir(9, 7.56)

        self.assertCountEqual(self.tabelaHash.valores(), ["ola!", True, 920, 7.56])

    def test_tabela_vazia_retorna_lista_vazia(self):
        self.assertListEqual(self.tabelaHash.valores(), [])

class TesteItens(unittest.TestCase):
    def setUp(self):
        self.tabelaHash = TabelaHashSondagemLinear()

    def test_tabela_ocupada_retorna_itens(self):
        self.tabelaHash.inserir(1, "ola!")
        self.tabelaHash.inserir(0.8, True)
        self.tabelaHash.inserir("sabado", 920)
        self.tabelaHash.inserir(9, 7.56)

        self.assertCountEqual(self.tabelaHash.itens(), [(1, "ola!"), (0.8, True), ("sabado", 920), (9, 7.56)])

    def test_tabela_vazia_retorna_lista_vazia(self):
        self.assertListEqual(self.tabelaHash.itens(), [])

class TesteLen(unittest.TestCase):
    def setUp(self):
        self.tabelaHash = TabelaHashSondagemLinear()

    def test_tabela_ocupada_retorna_qtd(self):
        self.tabelaHash.inserir(1, "ola!")
        self.tabelaHash.inserir(0.8, True)
        self.tabelaHash.inserir("sabado", 920)
        self.tabelaHash.inserir(9, 7.56)

        self.assertEqual(self.tabelaHash.__len__(), 4)

    def test_tabela_vazia_retorna_zero(self):
        self.assertEqual(self.tabelaHash.__len__(), 0)

class TesteStr(unittest.TestCase):
    def setUp(self):
        self.tabelaHash = TabelaHashSondagemLinear(5)

    def test_tabela_vazia_retorna_vazio_todas_posicoes(self):
        self.assertEqual(
            self.tabelaHash.__str__(),
            "0: VAZIO\n" \
            "1: VAZIO\n" \
            "2: VAZIO\n" \
            "3: VAZIO\n" \
            "4: VAZIO"
        )

    def test_tabela_ocupada_retorna_chave_valor(self):
        self.tabelaHash.inserir(1, "ola!")
        self.tabelaHash.inserir(2, True)
        self.tabelaHash.inserir(3, 920)
        self.tabelaHash.inserir(9, 7.56)

        self.assertEqual(
            self.tabelaHash.__str__(),
            "0: VAZIO\n" \
            "1: 1 -> ola!\n" \
            "2: 2 -> True\n" \
            "3: 3 -> 920\n" \
            "4: 9 -> 7.56"
        )

    def test_tabela_remocao_retorna_removido(self):
        self.tabelaHash.inserir(1, "ola!")
        self.tabelaHash.inserir(2, True)
        self.tabelaHash.inserir(3, 920)
        self.tabelaHash.inserir(9, 7.56)
        self.tabelaHash.remover(3)
        self.tabelaHash.remover(1)

        self.assertEqual(
            self.tabelaHash.__str__(),
            "0: VAZIO\n" \
            "1: REMOVIDO\n" \
            "2: 2 -> True\n" \
            "3: REMOVIDO\n" \
            "4: 9 -> 7.56"
        )

if __name__ == '__main__':
    unittest.main()

