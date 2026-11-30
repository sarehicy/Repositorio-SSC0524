# Repositorio-SSC0524
Repositório para anotações e algoritmos desenvolvidos para a disciplina de Verificação, Validação e Teste de Software do curso de Sistemas de Informação da USP.

## TDD| Desenvolvimento Orientado a Testes
Trata-se de uma abordagem de desenvolvimento de software na qual os testes são desenvolvidos antes das funções testadas, as quais são implementadas com base nos testes. O desenvolvimento do software ocorre de maneira incremental a partir do refinamento dos testes e do código.

### Ciclo (Red -> Green -> Refactor)
- **Red** <br>
Escreve-se um teste para uma funcionalidade ainda não implementada (portanto, ele falha).

- **Green** <br>
Implementa-se um código mínimo que faça o teste passar.

- **Refactor** <br>
Otimiza e aprimora-se o código existente, lembrando-se sempre de garantir que o teste continue passando.

## Programação por contrato
Paradigma de desenvolvimento de software que defende que todo módulo (classe, função) deve estabelecer um contrato com o restante do sistema. Este contrato deve declarar as **pré-condições**, **pós-condições** e **invariantes** que devem ser respeitadas durante a execução daquele módulo.

- Pré-condições: condições que devem ser verdadeiras antes da execução do módulo.
- Pós-condições: condições que devem ser verdadeiras após a execução do módulo.
- Invariantes: condições que devem permanecer verdadeiras antes e após a execução do módulo.
  
## Teste funcional
Objetivo: avaliar se um determinado recurso do sistema opera em conformidade com os requisitos funcionais. Trata-se de um teste baseado nas especificações, o código não deve ser considerado.

Etapas para o desenvolvimento de um teste funcional:
- Identificar o **domínio** (tipo e valor) dos dados de entrada e saída
- Identificar as **classes de equivalência** (normais e excepcionais): intervalos no domínio, sendo que todos os valores de um mesmo intervalo devem ser processados da mesma maneira
- Identificar representantes (valores) de cada classe: é interessante incluir os limites dos intervalos
- Criar casos de teste

Use da sua criatividade para identificar casos de borda (Ex: array tamanho 0, null)

## Teste unitário em Python com Unittest
Teste unitário: teste realizado em uma parte isolada do sistema, como uma função.
Conceitos fundamentais para a compreensão de teste unitário:

- **Caso de teste** <br>
Unidade individual de teste, verifica a resposta de um componente em razão de um conjunto de valores de entrada. No unittest, um caso de teste é criado com a classe Testcase, e então os testes são adicionados através de métodos.

- **Test suite** <br>
Coleção de casos de teste que são executados conjuntamente para demonstrar algum comportamento do software.

- **Fixtures** <br>
Conjunto de ações dedicadas a criação de um ambiente apropriado para a execução dos testes. Em unittest costuma-se usar o método setUp().

- **Test runner** <br>
Componente que executa os casos de teste e comunica os resultados ao usuário.

Unittest: biblioteca padrão do python utilizada para produzir e executar testes automatizados.
```
import unittest

class TestCalculatorSum(unittest.Testcase):
    def test_positive_sum(self):
        assertEqual(add(1,2), 3)

    def test_negative_sum(self)
        pass

class TestCalculatorSub(unittest.Testcase):
    def test_positive_sub(self):
        assertEqual(sub(5,3) 2)

if __name__ == '__main__':
    unittest.main()
    
```
 ## Teste estrutural 
Objetivo: garantir que toda a lógica do programa tenha sido exercitada e verificada, realizando a ***cobertura** de instruções e desvios*. Trata-se de um teste caixa-branca, ou seja, é necessário conhecimento sobre o código para realizá-lo. <br>

- Pode ser uma ótima ferramenta para lidar com o **paradoxo do pesticida**, que descreve o cenário em que um conjunto de testes tornam-se obsoletos diante da evolução do sistema por nunca serem revisados e atualizados.

### Coverage.py
Ferramenta que avalia métricas de cobertura de códigos em python. <br>
Por padrão, avalia a cobertura das instruções (statements) do código. Mas é possível incluir a cobertura de desvios usando `--branch`.<br>

- Como executar um programa com coverage.py:
```
#ao invés de
python3 -m unittest test_tabelaHash.py

#utilize
python3 -m coverage run -m unittest test_tabelaHash.py
```

- Como visualizar os resultados:
```
python3 -m coverage report

#para mais detalhes
python3 -m coverage html
```

### MC/DC | Cobertura de condição/decisão modificada
Trata-se de uma *métrica de cobertura de código* utilizada especialmente em cenários onde é necessário testar muitas combinações diferentes de condições, o que tornaria o processo inviável. Seu objetivo é levar à otimização, e consequentemente à redução, dos casos de teste.

**Cenário: decisão baseada em múltiplas condições**
```
if A && B && C && D:
  return E
```
**Solução:**
- Identificar condições que contribuem individualmente para com o resultado
- Escrever os testes com base nos pares de independência, descartando testes que levariam a cenários já cobertos por outros testes.

## Teste de mutação
Objetivo: calcular a eficiência de um conjunto de testes, identificando testes fracos ou insuficientes.
Consiste em introduzir alterações no código de produção e executar os casos de teste sobre o código modificado (mutante). As alterações são inseridas de forma arbitrária, portanto devem ser vistas como bugs. Dessa forma se o mutante passar nos casos de teste, consideramos que os testes não são bons o suficiente.

