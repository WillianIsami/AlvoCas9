"""Testes sobre as sequencias biologicas reais versionadas no projeto.

Estes testes protegem os numeros citados em
``docs/RESULTADO_SEQUENCIA_REAL.md``, em ``data/real/README.md`` e na
monografia. Se uma alteracao no scanner ou nos filtros mudar qualquer um deles,
estes testes falham e obrigam a atualizar os documentos junto com o codigo.

Sao quatro genes de Saccharomyces cerevisiae S288C, escolhidos por serem alvos
ou marcadores de uso corrente em levedura e por cobrirem uma faixa de GC de
40,21% a 49,02%. A razao de usar mais de um esta no proprio resultado: o desvio
entre a contagem observada e a prevista pelo modelo de composicao varia de
-5,1% a +20,4% entre eles, e um gene so nao mostraria isso.
"""

from __future__ import annotations

import collections
import hashlib
from pathlib import Path

import pytest

from alvocas9.analysis.features import add_candidate_features
from alvocas9.analysis.filters import APPROVED, CAUTION, FAILED, apply_filters
from alvocas9.config import PipelineConfig
from alvocas9.core.scanner import scan_records
from alvocas9.validation.dna_validator import validate_fasta

DIRETORIO = Path(__file__).resolve().parents[1] / "data" / "real"

# Cada entrada registra o que foi medido e documentado para o gene. As chaves
# correspondem uma a uma ao que os documentos afirmam.
GENES: dict[str, dict[str, object]] = {
    "ADE2": {
        "arquivo": "ADE2_scerevisiae.fasta",
        "identificador": "ADE2_YOR128C",
        "tamanho": 1716,
        "sha256": "e8a7e4e218061b7b19f7d3551a5b411817e21f0fb3bc1c7e1c35fee27c68ba34",
        "codon_final": "TAA",
        "pams_mais": 80,
        "pams_menos": 62,
        "pams_total": 142,
        "pams_pulados": 2,
        "candidatos": 140,
        "fitas": {"+": 78, "-": 62},
        "aprovados": 80,
        "cautela": 60,
        "fora_da_faixa_de_gc": 55,
    },
    "CAN1": {
        "arquivo": "CAN1_scerevisiae.fasta",
        "identificador": "CAN1_YEL063C",
        "tamanho": 1773,
        "sha256": "99bc04d4b415db3c8fb65d7d9d34f3d590f634d7e072bb7956cf42fcaebb2093",
        "codon_final": "TAG",
        "pams_mais": 103,
        "pams_menos": 77,
        "pams_total": 180,
        "pams_pulados": 0,
        "candidatos": 180,
        "fitas": {"+": 103, "-": 77},
        "aprovados": 98,
        "cautela": 82,
        "fora_da_faixa_de_gc": 79,
    },
    "URA3": {
        "arquivo": "URA3_scerevisiae.fasta",
        "identificador": "URA3_YEL021W",
        "tamanho": 804,
        "sha256": "8e60fa349bc0bca98487eff63ee5543ea2ad02d3948211debb144178ca35f935",
        "codon_final": "TAA",
        "pams_mais": 60,
        "pams_menos": 21,
        "pams_total": 81,
        "pams_pulados": 2,
        "candidatos": 79,
        "fitas": {"+": 59, "-": 20},
        "aprovados": 52,
        "cautela": 27,
        "fora_da_faixa_de_gc": 26,
    },
    "HIS3": {
        "arquivo": "HIS3_scerevisiae.fasta",
        "identificador": "HIS3_YOR202W",
        "tamanho": 663,
        "sha256": "bc7674c5a40a15001c0bfe7ca4b5ad99dfc8c1641825fdb60a0b43b69f5a9159",
        "codon_final": "TAG",
        "pams_mais": 39,
        "pams_menos": 37,
        "pams_total": 76,
        "pams_pulados": 1,
        "candidatos": 75,
        "fitas": {"+": 39, "-": 36},
        "aprovados": 58,
        "cautela": 17,
        "fora_da_faixa_de_gc": 11,
    },
}

CODONS_DE_PARADA = ("TAA", "TAG", "TGA")


def _caminho(gene: str) -> Path:
    return DIRETORIO / str(GENES[gene]["arquivo"])


def _sequencia(gene: str) -> str:
    return validate_fasta(_caminho(gene)).records[0].sequence


@pytest.mark.parametrize("gene", sorted(GENES))
def test_real_sequence_file_is_intact(gene: str) -> None:
    """Confere cada sequencia pelo hash registrado em data/real/README.md."""

    esperado = GENES[gene]
    sequencia = _sequencia(gene)

    assert len(sequencia) == esperado["tamanho"]
    assert set(sequencia) <= set("ACGT")
    assert hashlib.sha256(sequencia.encode()).hexdigest() == esperado["sha256"]


@pytest.mark.parametrize("gene", sorted(GENES))
def test_real_sequence_is_a_complete_coding_sequence(gene: str) -> None:
    """Verificacao biologica: fase, inicio, fim e ausencia de parada interna.

    A ausencia de codon de parada interno e a checagem mais informativa: uma
    sequencia truncada, fora de fase ou invertida quase certamente teria pelo
    menos um.
    """

    sequencia = _sequencia(gene)

    assert len(sequencia) % 3 == 0
    assert sequencia[:3] == "ATG"
    assert sequencia[-3:] == GENES[gene]["codon_final"]

    paradas_internas = [
        posicao
        for posicao in range(0, len(sequencia) - 3, 3)
        if sequencia[posicao : posicao + 3] in CODONS_DE_PARADA
    ]
    assert paradas_internas == []


@pytest.mark.parametrize("gene", sorted(GENES))
def test_real_sequence_validates_without_errors_or_warnings(gene: str) -> None:
    report = validate_fasta(_caminho(gene))

    assert report.valid is True
    assert report.errors == []
    assert report.warnings == []
    assert report.records[0].sequence_id == GENES[gene]["identificador"]


@pytest.mark.parametrize("gene", sorted(GENES))
def test_real_sequence_produces_the_documented_counts(gene: str, tmp_path: Path) -> None:
    esperado = GENES[gene]
    caminho = _caminho(gene)
    config = PipelineConfig(input_path=caminho, output_dir=tmp_path / "out")
    report = validate_fasta(caminho)

    scan_result = scan_records(report.records, config)
    stats = scan_result.stats_by_sequence[str(esperado["identificador"])]
    candidates = apply_filters(add_candidate_features(scan_result.candidates), config)

    assert stats.pams_found_plus == esperado["pams_mais"]
    assert stats.pams_found_minus == esperado["pams_menos"]
    assert stats.pams_found_total == esperado["pams_total"]
    assert stats.pams_skipped_insufficient_upstream_total == esperado["pams_pulados"]

    assert len(candidates) == esperado["candidatos"]
    assert collections.Counter(row["strand"] for row in candidates) == esperado["fitas"]

    status = collections.Counter(row["filter_status"] for row in candidates)
    assert status[APPROVED] == esperado["aprovados"]
    assert status[CAUTION] == esperado["cautela"]
    assert status[FAILED] == 0

    fora = sum(
        1
        for row in candidates
        if not (config.min_gc <= float(row["gc_percent"]) <= config.max_gc)
    )
    assert fora == esperado["fora_da_faixa_de_gc"]


@pytest.mark.parametrize("gene", sorted(GENES))
def test_pam_counts_equal_the_dinucleotide_counts(gene: str, tmp_path: Path) -> None:
    """Identidade exata entre a contagem de PAMs e a de dinucleotideos.

    Um PAM NGG na fita direta e um ``GG`` que tenha ao menos uma base antes de
    si, porque sem ela nao ha posicao para o N. Na fita reversa complementar um
    ``GG`` corresponde a um ``CC`` da sequencia original, e o N fica depois
    dele. As duas contagens podem ser feitas sem o scanner, e por isso servem de
    verificacao independente: elas nao toleram desvio nenhum, ao contrario do
    modelo probabilistico, que estima em vez de contar.
    """

    esperado = GENES[gene]
    caminho = _caminho(gene)
    config = PipelineConfig(input_path=caminho, output_dir=tmp_path / "out")
    report = validate_fasta(caminho)
    sequencia = report.records[0].sequence
    tamanho = len(sequencia)

    gg_com_base_antes = sum(
        1 for i in range(1, tamanho - 1) if sequencia[i : i + 2] == "GG"
    )
    cc_com_base_depois = sum(
        1 for i in range(0, tamanho - 2) if sequencia[i : i + 2] == "CC"
    )

    stats = scan_records(report.records, config).stats_by_sequence[
        str(esperado["identificador"])
    ]

    assert stats.pams_found_plus == gg_com_base_antes
    assert stats.pams_found_minus == cc_com_base_depois


@pytest.mark.parametrize("gene", sorted(GENES))
def test_pam_counts_stay_within_an_order_of_magnitude_of_the_model(gene: str) -> None:
    """O modelo de composicao acerta a ordem de grandeza, nao o valor exato.

    Para o padrao NGG, a chance de uma posicao iniciar um PAM e ``f(G)**2`` na
    fita direta e ``f(C)**2`` na reversa complementar. O modelo supoe
    independencia entre as posicoes, hipotese que DNA real nao satisfaz: nos
    quatro genes o desvio do total vai de -5,1% a +20,4%, e o da fita direta do
    CAN1 chega a +31,3%, porque o gene tem excesso de ``GG``. A tolerancia de
    50% existe para flagrar erro de ordem de grandeza na busca, que e o que
    este teste consegue detectar; a verificacao exata esta no teste de
    dinucleotideos acima.
    """

    esperado = GENES[gene]
    sequencia = _sequencia(gene)
    tamanho = len(sequencia)

    previsto_mais = tamanho * (sequencia.count("G") / tamanho) ** 2
    previsto_menos = tamanho * (sequencia.count("C") / tamanho) ** 2

    assert abs(int(esperado["pams_mais"]) - previsto_mais) / previsto_mais < 0.50
    assert abs(int(esperado["pams_menos"]) - previsto_menos) / previsto_menos < 0.50


def test_the_gc_band_rejects_less_as_the_gene_gc_rises() -> None:
    """A faixa fixa de GC mede a composicao do gene, e nao o candidato.

    A proporcao de candidatos fora da faixa padrao de 40% a 60% cai conforme o
    GC do gene sobe. Este teste fixa essa relacao, que e o fundamento da
    limitacao discutida na secao 4.10 da monografia.
    """

    proporcoes = {
        gene: int(dados["fora_da_faixa_de_gc"]) / int(dados["candidatos"])
        for gene, dados in GENES.items()
    }

    assert (
        proporcoes["HIS3"]
        < proporcoes["URA3"]
        < proporcoes["ADE2"]
        < proporcoes["CAN1"]
    )
    assert proporcoes["HIS3"] < 0.20
    assert proporcoes["CAN1"] > 0.40
