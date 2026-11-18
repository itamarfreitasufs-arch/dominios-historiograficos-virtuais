#!/usr/bin/env python3
"""Varredura lexical de um domínio (passo 3 do procedimento da skill Domínios historiográficos virtuais).

Uso:
  python3 varredura.py corpus.csv vocabulario.txt --id id_local --pergunta pergunta --ano ano_defesa [--saida candidatas.csv]

vocabulario.txt: uma expressão regular por linha (sem distinguir maiúsculas), linhas
vazias e iniciadas por # são ignoradas. Escreva o vocabulário ANTES de ler as perguntas.

A busca só gera candidatas. A triagem (E, A, X, O) é feita pelo leitor, uma a uma.
Saída: candidatas.csv e, na tela, contagem por janela e taxa por mil reconstruídas.
"""
import argparse, csv, re, sys, unicodedata

JANELAS = [(1996, 2000), (2001, 2005), (2006, 2010), (2011, 2015), (2016, 2020), (2021, 2024)]


def norm(s):
    return unicodedata.normalize("NFC", s or "")


def carregar_vocabulario(caminho):
    pats = []
    with open(caminho, encoding="utf-8") as f:
        for linha in f:
            linha = linha.strip()
            if linha and not linha.startswith("#"):
                pats.append(re.compile(linha, re.IGNORECASE))
    if not pats:
        sys.exit("vocabulário vazio")
    return pats


def janela(ano):
    for a, b in JANELAS:
        if a <= ano <= b:
            return f"{a}-{b}"
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("corpus")
    ap.add_argument("vocabulario")
    ap.add_argument("--id", default="id_local")
    ap.add_argument("--pergunta", default="pergunta")
    ap.add_argument("--ano", default="ano_defesa")
    ap.add_argument("--saida", default="candidatas.csv")
    a = ap.parse_args()

    pats = carregar_vocabulario(a.vocabulario)
    total_janela, cand_janela, candidatas = {}, {}, []
    total = comp = 0
    with open(a.corpus, encoding="utf-8-sig", newline="") as f:
        rd = csv.DictReader(f)
        for col in (a.id, a.pergunta, a.ano):
            if col not in rd.fieldnames:
                sys.exit(f"coluna ausente: {col}; colunas: {rd.fieldnames}")
        for r in rd:
            total += 1
            p = norm(r[a.pergunta]).strip()
            if not p:
                continue
            comp += 1
            try:
                ano = int(float(r[a.ano]))
            except (TypeError, ValueError):
                ano = None
            j = janela(ano) if ano else None
            if j:
                total_janela[j] = total_janela.get(j, 0) + 1
            achados = sorted({m.group(0).lower() for pt in pats for m in pt.finditer(p)})
            if achados:
                candidatas.append({"id": r[a.id], "ano": ano or "", "termos": "; ".join(achados), "pergunta": p})
                if j:
                    cand_janela[j] = cand_janela.get(j, 0) + 1

    with open(a.saida, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["id", "ano", "termos", "pergunta"])
        w.writeheader()
        w.writerows(sorted(candidatas, key=lambda x: (x["ano"] == "", x["ano"], x["id"])))

    print(f"registros: {total}; com pergunta: {comp}; candidatas: {len(candidatas)}")
    print("janela      candidatas  reconstruídas  por mil")
    for aa, bb in JANELAS:
        j = f"{aa}-{bb}"
        n, d = cand_janela.get(j, 0), total_janela.get(j, 0)
        print(f"{j}  {n:10d}  {d:13d}  {(1000*n/d if d else 0):7.1f}")


if __name__ == "__main__":
    main()
