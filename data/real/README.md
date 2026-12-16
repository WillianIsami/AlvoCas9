# Sequência pública curada

Este diretório contém as sequências biológicas reais usadas para avaliar o
pipeline além dos arquivos sintéticos de exemplo. A procedência de cada uma está
registrada em detalhe para que a execução possa ser repetida e conferida por
terceiros.

São quatro genes de *Saccharomyces cerevisiae* S288C, escolhidos por serem alvos
ou marcadores de uso corrente em levedura e por cobrirem uma faixa de conteúdo GC
que vai de 40,21% a 49,02%. A faixa importa: o número de sítios que uma sequência
oferece depende da sua composição de bases, e um único gene não mostra o quanto
essa dependência pesa.

| Arquivo | Gene | ORF | Tamanho | GC |
| --- | --- | --- | --- | --- |
| `ADE2_scerevisiae.fasta` | ADE2 | YOR128C | 1.716 pb | 40,21% |
| `CAN1_scerevisiae.fasta` | CAN1 | YEL063C | 1.773 pb | 41,06% |
| `URA3_scerevisiae.fasta` | URA3 | YEL021W | 804 pb | 43,28% |
| `HIS3_scerevisiae.fasta` | HIS3 | YOR202W | 663 pb | 49,02% |

O ADE2 foi o primeiro a entrar, em 17/11/2026, e tem a documentação mais
detalhada. Os outros três entraram em 15/12/2026 e seguiram exatamente o mesmo
procedimento de curadoria.

## ADE2_scerevisiae.fasta

### O que é

Sequência genômica do gene **ADE2** (*fosforribosilaminoimidazol
carboxilase*) de *Saccharomyces cerevisiae*, linhagem de referência S288C. O
identificador sistemático do gene é **YOR128C**.

### Por que este gene foi escolhido

- **É o alvo canônico de CRISPR-Cas9 em levedura.** A interrupção do ADE2
  bloqueia a via de biossíntese de adenina e faz a colônia acumular um pigmento
  vermelho, o que torna o resultado da edição visível a olho nu. Por isso o gene
  é amplamente usado como controle em trabalhos de edição genômica em levedura.
- **É organismo modelo.** Evita a discussão ética que uma sequência humana
  traria, sem perder relevância para o tema.
- **Tem tamanho adequado.** Com 1.716 pares de base, produz um número de
  candidatos grande o bastante para análise estatística e pequeno o bastante
  para que o relatório continue legível.
- **É um gene sem íntrons**, então a sequência genômica corresponde
  integralmente à região codificante, o que simplifica a interpretação.

### Procedência

| Campo | Valor |
| --- | --- |
| Fonte | Ensembl REST API |
| URL | `https://rest.ensembl.org/sequence/id/YOR128C?type=genomic;content-type=text/x-fasta` |
| Ensembl release | 116 |
| Assembly | R64-1-1 |
| Localização | cromossomo XV, posições 564476 a 566191 |
| Fita | menos (`-1`); a sequência foi entregue já na orientação codificante |
| Data de acesso | 17 de novembro de 2026 |
| Tamanho | 1.716 pares de base |
| Alfabeto | apenas A, C, G e T, sem bases ambíguas |
| GC | 40,21% |

### Conversão para coordenadas do cromossomo

O `YOR128C` fica na fita menos do cromossomo XV, e a sequência foi entregue já
na orientação codificante. O arquivo é, portanto, o complemento reverso do
intervalo informado acima, que está em coordenadas da fita direta. Para cruzar
uma posição deste arquivo com um navegador genômico:

```text
posicao_cromossomo = 566192 - posicao_no_arquivo
```

A posição 1 do arquivo equivale à 566191 do cromossomo, e a posição 1.716, à
564476. Em consequência, as fitas que o pipeline reporta são relativas a este
arquivo e não ao cromossomo: a fita que ele chama de direta é a codificante do
gene, que no cromossomo XV é a fita menos.

### Integridade

| Item | SHA-256 |
| --- | --- |
| Arquivo como baixado | `0fa229b2de0430c34889d876ef9d92194473692a07f3a08eb41721f1f818934e` |
| Sequência, sem cabeçalho | `e8a7e4e218061b7b19f7d3551a5b411817e21f0fb3bc1c7e1c35fee27c68ba34` |
| Arquivo versionado aqui | `f0cc9a30b55337c975228bfcbf0a371954cc4b55f3eb12c6b78746ead23318c0` |

A **sequência** versionada é byte a byte idêntica à baixada. A única alteração
foi no cabeçalho FASTA: o original era
`>YOR128C. chromosome:R64-1-1:XV:564476:566191:-1`, e foi reescrito para
incluir o nome do gene, o organismo e a procedência de forma legível. O hash da
sequência sem cabeçalho permite confirmar que nada no conteúdo mudou.

### Verificações feitas antes de versionar

Além da validação pelo próprio pipeline, que não encontrou erros nem avisos:

- o tamanho confere com o intervalo de coordenadas informado: 566191 − 564476 + 1 = 1.716;
- o tamanho é múltiplo de três, correspondendo a 572 códons;
- o primeiro códon é `ATG`, de início;
- o último códon é `TAA`, de parada;
- **não há nenhum códon de parada interno**, o que confirma que a sequência está
  completa, na fase correta e na orientação correta;
- o número de códons corresponde à proteína ADE2 anotada, de 571 aminoácidos
  mais o códon de parada.

A ausência de códons de parada internos é a verificação mais informativa: uma
sequência truncada, deslocada de fase ou invertida quase certamente
apresentaria pelo menos um.

### Como obter novamente

```bash
curl -o ADE2_original.fasta \
  "https://rest.ensembl.org/sequence/id/YOR128C?type=genomic;content-type=text/x-fasta"
```

Conferir que o SHA-256 da sequência, desconsiderando o cabeçalho, é o registrado
acima. O conteúdo pode mudar em releases futuras do Ensembl se a anotação do
gene for revisada; por isso o release e o assembly estão registrados.

## CAN1_scerevisiae.fasta

### O que é

Sequência genômica do gene **CAN1** (*arginina permease*) de *Saccharomyces
cerevisiae* S288C. Identificador sistemático **YEL063C**.

### Por que este gene foi escolhido

- **É o outro alvo canônico de CRISPR-Cas9 em levedura.** O trabalho que
  estabeleceu o uso do sistema em *S. cerevisiae* desenhou guias contra o CAN1 e
  contra o ADE2, e os dois seguem sendo os alvos de referência da área.
- **Tem leitura fenotípica própria.** A perda de função do CAN1 torna a célula
  resistente à canavanina, o que faz dele o alvo clássico dos ensaios de mutação
  direta em levedura.
- **Tem GC próximo ao do ADE2**, 41,06% contra 40,21%, o que serve de controle:
  dois genes de composição parecida devem produzir densidades de sítios
  parecidas, e qualquer divergência grande entre eles precisa de explicação.

### Procedência

| Campo | Valor |
| --- | --- |
| Fonte | Ensembl REST API |
| URL | `https://rest.ensembl.org/sequence/id/YEL063C?type=genomic;content-type=text/x-fasta` |
| Ensembl release | 116 |
| Assembly | R64-1-1 |
| Localização | cromossomo V, posições 31694 a 33466 |
| Fita | menos (`-1`); a sequência foi entregue já na orientação codificante |
| Data de acesso | 15 de dezembro de 2026 |
| Tamanho | 1.773 pares de base |
| Alfabeto | apenas A, C, G e T, sem bases ambíguas |
| Composição | A 26,23% · T 32,71% · G 21,04% · C 20,02% · GC 41,06% |

Como o YEL063C está na fita menos, vale a mesma conversão do ADE2:

```text
posicao_cromossomo = 33467 - posicao_no_arquivo
```

### Integridade

| Item | SHA-256 |
| --- | --- |
| Arquivo como baixado | `0cad46abd302bf58f8190806f691208df4fd9a9b2136b51b43b0c9d96e96f185` |
| Sequência, sem cabeçalho | `99bc04d4b415db3c8fb65d7d9d34f3d590f634d7e072bb7956cf42fcaebb2093` |
| Arquivo versionado aqui | `1c6e8c9e358cdf0bd00d0a0dbc2f46ac119493a22c71e10747e692e18a8b4020` |

Cabeçalho original: `>YEL063C. chromosome:R64-1-1:V:31694:33466:-1`.

### Verificações feitas antes de versionar

- tamanho confere com o intervalo: 33466 − 31694 + 1 = 1.773;
- múltiplo de três, correspondendo a 591 códons;
- primeiro códon `ATG`, último `TAG`, de parada;
- **nenhum códon de parada interno**;
- 590 aminoácidos mais o códon de parada, igual à proteína Can1 anotada;
- validação do pipeline sem erros nem avisos.

## URA3_scerevisiae.fasta

### O que é

Sequência genômica do gene **URA3** (*orotidina-5'-fosfato descarboxilase*) de
*Saccharomyces cerevisiae* S288C. Identificador sistemático **YEL021W**.

### Por que este gene foi escolhido

- **É o marcador seletivo mais usado em levedura.** Permite seleção nos dois
  sentidos: a função confere crescimento sem uracila, e a perda de função confere
  resistência ao ácido 5-fluoroorótico.
- **Tem a assimetria mais forte entre G e C do conjunto**, 26,62% contra 16,67%.
  É o caso em que o modelo refinado mais se afasta do modelo uniforme, porque
  prevê quase três vezes mais sítios em uma fita do que na outra. Serve
  justamente para verificar se o pipeline reproduz essa assimetria.
- **É curto**, com 804 pares de base, o que permite conferir resultados à mão com
  esforço razoável.

### Procedência

| Campo | Valor |
| --- | --- |
| Fonte | Ensembl REST API |
| URL | `https://rest.ensembl.org/sequence/id/YEL021W?type=genomic;content-type=text/x-fasta` |
| Ensembl release | 116 |
| Assembly | R64-1-1 |
| Localização | cromossomo V, posições 116167 a 116970 |
| Fita | mais (`1`); a orientação do arquivo é a do cromossomo |
| Data de acesso | 15 de dezembro de 2026 |
| Tamanho | 804 pares de base |
| Alfabeto | apenas A, C, G e T, sem bases ambíguas |
| Composição | A 30,60% · T 26,12% · G 26,62% · C 16,67% · GC 43,28% |

Como o YEL021W está na fita mais, a conversão é direta:

```text
posicao_cromossomo = 116166 + posicao_no_arquivo
```

### Integridade

| Item | SHA-256 |
| --- | --- |
| Arquivo como baixado | `2b06e5529a223b774bf170d3a314725bd52b015094baa0057bf28aaf460fec94` |
| Sequência, sem cabeçalho | `8e60fa349bc0bca98487eff63ee5543ea2ad02d3948211debb144178ca35f935` |
| Arquivo versionado aqui | `5cf38f3f78d0ca27b9bb4cf236d006a277ed79152620019778c6a1ad925fc3e2` |

Cabeçalho original: `>YEL021W. chromosome:R64-1-1:V:116167:116970:1`.

### Verificações feitas antes de versionar

- tamanho confere com o intervalo: 116970 − 116167 + 1 = 804;
- múltiplo de três, correspondendo a 268 códons;
- primeiro códon `ATG`, último `TAA`, de parada;
- **nenhum códon de parada interno**;
- 267 aminoácidos mais o códon de parada, igual à proteína Ura3 anotada;
- validação do pipeline sem erros nem avisos.

## HIS3_scerevisiae.fasta

### O que é

Sequência genômica do gene **HIS3** (*imidazolglicerol-fosfato desidratase*) de
*Saccharomyces cerevisiae* S288C. Identificador sistemático **YOR202W**.

### Por que este gene foi escolhido

- **É marcador auxotrófico clássico**, usado em construções de levedura há
  décadas, inclusive como repórter em sistemas de duplo híbrido.
- **Tem o GC mais alto do conjunto**, 49,02%, próximo dos 50% de uma sequência
  uniforme. É o caso em que o modelo baseado em bases equiprováveis deveria
  funcionar razoavelmente, e serve para mostrar que o erro daquele modelo cresce
  conforme a sequência se afasta da uniformidade.
- **É o mais curto do conjunto**, com 663 pares de base.

### Procedência

| Campo | Valor |
| --- | --- |
| Fonte | Ensembl REST API |
| URL | `https://rest.ensembl.org/sequence/id/YOR202W?type=genomic;content-type=text/x-fasta` |
| Ensembl release | 116 |
| Assembly | R64-1-1 |
| Localização | cromossomo XV, posições 721946 a 722608 |
| Fita | mais (`1`); a orientação do arquivo é a do cromossomo |
| Data de acesso | 15 de dezembro de 2026 |
| Tamanho | 663 pares de base |
| Alfabeto | apenas A, C, G e T, sem bases ambíguas |
| Composição | A 27,30% · T 23,68% · G 26,24% · C 22,78% · GC 49,02% |

```text
posicao_cromossomo = 721945 + posicao_no_arquivo
```

### Integridade

| Item | SHA-256 |
| --- | --- |
| Arquivo como baixado | `d2c57823f4ff333ef6dd2ed4546c1086e62d89bc3318fb9a2031459e353273b7` |
| Sequência, sem cabeçalho | `bc7674c5a40a15001c0bfe7ca4b5ad99dfc8c1641825fdb60a0b43b69f5a9159` |
| Arquivo versionado aqui | `55efdacb95b36f6b13fe033f1bae7a65161511f2df0a7c3dae5278141c204c15` |

Cabeçalho original: `>YOR202W. chromosome:R64-1-1:XV:721946:722608:1`.

### Verificações feitas antes de versionar

- tamanho confere com o intervalo: 722608 − 721946 + 1 = 663;
- múltiplo de três, correspondendo a 221 códons;
- primeiro códon `ATG`, último `TAG`, de parada;
- **nenhum códon de parada interno**;
- 220 aminoácidos mais o códon de parada, igual à proteína His3 anotada;
- validação do pipeline sem erros nem avisos.

## Resultado das execuções

Medido em 15/12/2026, com a configuração padrão: PAM NGG, protospacer de 20
nucleotídeos, GC de 40% a 60%, homopolímero máximo de 4 e modo estrito.

| Gene | GC | PAMs + | PAMs − | Total | Candidatos | Fora da faixa de GC |
| --- | --- | --- | --- | --- | --- | --- |
| ADE2 | 40,21% | 80 | 62 | 142 | 140 | 55 (39,3%) |
| CAN1 | 41,06% | 103 | 77 | 180 | 180 | 79 (43,9%) |
| URA3 | 43,28% | 60 | 21 | 81 | 79 | 26 (32,9%) |
| HIS3 | 49,02% | 39 | 37 | 76 | 75 | 11 (14,7%) |

Dois resultados saem daqui.

O primeiro é uma **identidade exata**, que vale como verificação do núcleo: o
número de PAMs na fita direta é igual ao número de dinucleotídeos `GG` da
sequência que têm pelo menos uma base antes de si, e o número na fita reversa
complementar é igual ao número de `CC` com pelo menos uma base depois. Isso vale
nos quatro genes, sem exceção, e é conferível sem executar o pipeline.

O segundo é que a **proporção de candidatos fora da faixa de GC cai conforme o GC
do gene sobe**, de 43,9% no CAN1 a 14,7% no HIS3. A faixa fixa de 40% a 60% não
está medindo uma propriedade do candidato, e sim a distância entre a composição
do gene e a faixa escolhida.

## Termos de uso e escopo

### Termos de uso

Os dados de genoma distribuídos pelo Ensembl são de uso livre, inclusive para
fins acadêmicos. O genoma de referência de *S. cerevisiae* S288C é mantido pelo
*Saccharomyces* Genome Database e distribuído publicamente.

### Aviso de escopo

A presença desta sequência real não altera o escopo do projeto. Os candidatos
identificados continuam sendo candidatos in silico, resultado de triagem
computacional exploratória, sem nenhuma recomendação experimental, clínica ou
terapêutica.
