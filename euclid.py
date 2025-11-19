from math import sqrt
from typing import Dict, List, Tuple

# load Database Function to memory
from loaddb import loaddatabase

# Setup logging
import logging
logging.basicConfig(filename='euclid.log', level=logging.ERROR)

# Carregar Bases de dados
# Estas bases são carregadas na memória quando o módulo é importado.
basepeople: Dict = loaddatabase('people')
baseitem: Dict = loaddatabase('item')


def euclidiana(base: Dict, usuario1: str, usuario2: str) -> float:
    """
    Calcula a pontuação de similaridade entre dois usuários com base na distância euclidiana.

    Args:
        base (Dict): O dicionário de dados (usuários ou itens).
        usuario1 (str): O nome do primeiro usuário.
        usuario2 (str): O nome do segundo usuário.

    Returns:
        float: Um valor de similaridade entre 0 e 1, onde 1 significa que são idênticos.
    """
    si = {}
    for item in base.get(usuario1, {}):
        if item in base.get(usuario2, {}):
            si[item] = 1

    if len(si) == 0:
        return 0

    soma = sum([pow(base[usuario1][item] - base[usuario2][item], 2)
                for item in base[usuario1] if item in base[usuario2]])
    
    return 1 / (1 + sqrt(soma))


def getSimilares(base: Dict, usuario: str) -> List[Tuple[float, str]]:
    """
    Encontra os usuários (ou itens) mais similares a um usuário de referência.

    Args:
        base (Dict): O dicionário de dados.
        usuario (str): O usuário (ou item) de referência.

    Returns:
        List[Tuple[float, str]]: Uma lista de tuplas, onde cada tupla contém a
                                 pontuação de similaridade e o nome do usuário/item similar.
    """
    similaridade = [(euclidiana(base, usuario, outro), outro)
                    for outro in base if outro != usuario]
    similaridade.sort(reverse=True)
    return similaridade[0:30]


def getRecomendacoesUsuario(base: Dict, usuario: str) -> List[Tuple[float, str]]:
    """
    Gera uma lista de recomendações de itens para um determinado usuário.

    Baseia-se nos itens consumidos por outros usuários com gostos similares.

    Args:
        base (Dict): O dicionário de dados de usuários.
        usuario (str): O usuário para o qual as recomendações serão geradas.

    Returns:
        List[Tuple[float, str]]: Uma lista de tuplas com a pontuação da recomendação
                                 e o nome do item recomendado.
    """
    totais = {}
    somaSimilaridade = {}
    for outro in base:
        if outro == usuario:
            continue
        similaridade = euclidiana(base, usuario, outro)

        if similaridade <= 0:
            continue

        for item in base[outro]:
            if item not in base[usuario]:
                totais.setdefault(item, 0)
                totais[item] += base[outro][item] * similaridade
                somaSimilaridade.setdefault(item, 0)
                somaSimilaridade[item] += similaridade

    rankings = [(total / somaSimilaridade[item], item) for item, total in totais.items() if somaSimilaridade.get(item, 0) > 0]
    rankings.sort(reverse=True)
    return rankings[0:30]


def calculaItensSimilares(base: Dict) -> Dict[str, List[Tuple[float, str]]]:
    """
    Cria uma matriz de similaridade de itens.

    Para cada item, pré-calcula uma lista dos outros itens mais similares.
    Este processo é computacionalmente intensivo e geralmente é feito em batch.

    Args:
        base (Dict): O dicionário de dados de itens.

    Returns:
        Dict[str, List[Tuple[float, str]]]: Um dicionário onde cada chave é um item e o valor
                                            é uma lista de itens similares com suas pontuações.
    """
    result = {}
    for item in base:
        notas = getSimilares(base, item)
        result[item] = notas
    return result


def getRecomendacoesItens(baseUsuario: Dict, similaridadeItens: Dict, usuario: str) -> List[Tuple[float, str]]:
    """
    Gera recomendações para um usuário com base na similaridade entre itens (Item-based filtering).

    Args:
        baseUsuario (Dict): O dicionário de dados de usuários.
        similaridadeItens (Dict): A matriz de similaridade de itens pré-calculada.
        usuario (str): O usuário para o qual as recomendações serão geradas.

    Returns:
        List[Tuple[float, str]]: Uma lista de tuplas com a pontuação da recomendação
                                 e o nome do item recomendado.
    """
    notasUsuario = baseUsuario[usuario]
    notas = {}
    totalSimilaridade = {}
    for (item, nota) in notasUsuario.items():
        for (similaridade, item2) in similaridadeItens.get(item, []):
            if item2 in notasUsuario:
                continue
            notas.setdefault(item2, 0)
            notas[item2] += similaridade * nota
            totalSimilaridade.setdefault(item2, 0)
            totalSimilaridade[item2] += similaridade

    rankings = [(score / totalSimilaridade[item], item) for item, score in notas.items() if totalSimilaridade.get(item, 0) > 0]
    rankings.sort(reverse=True)
    return rankings
