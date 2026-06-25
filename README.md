# Made in Italy Export Intelligence

Analisi data driven dei flussi export italiani per identificare le opportunità di mercato più promettenti per il Made in Italy.

## Domanda di ricerca

Quali paesi rappresentano le migliori opportunità di crescita per l'export italiano, combinando dimensione del mercato attuale e tasso di crescita storico?

## Fonte dati

Eurostat, dataset EXT_TEC03, export italiano per paese partner, periodo 2015-2024. Valori in migliaia di euro, aggregati su tutti i settori (TOTAL).

## Metodologia

Per ogni paese di destinazione sono calcolate due metriche: il valore medio annuo di export (dimensione del mercato) e il tasso di crescita annuo composto, CAGR, tra il primo e l'ultimo anno disponibile nei dati. Le due metriche sono combinate in una opportunity matrix, con le mediane di entrambi gli assi che dividono il grafico in quattro quadranti naturali.

## Risultati principali

![Opportunity Matrix](visuals/opportunity_matrix.png)

Gli Stati Uniti emergono come il mercato prioritario più chiaro: combinano una dimensione di export già rilevante con il tasso di crescita più alto tra i mercati osservati.

Polonia e Repubblica Ceca rappresentano i mercati emergenti più interessanti dell'Europa orientale, con crescita elevata su una base di partenza ancora contenuta.

Germania, Francia, Regno Unito e Svizzera restano i mercati maturi e strutturali dell'export italiano, con volumi elevati ma crescita più contenuta, segno di relazioni commerciali già consolidate.

## Limiti dell'analisi

La Russia è esclusa dal grafico per via di una contrazione export estrema, riconducibile alle sanzioni internazionali successive al 2022, che distorcerebbe la lettura comparativa con gli altri mercati.

L'analisi è aggregata su tutti i settori merceologici insieme. Una scomposizione per comparto (food, fashion, design, macchinari) potrebbe rivelare dinamiche differenti rispetto al quadro complessivo qui presentato.

Il CAGR calcolato tra un solo anno iniziale e un solo anno finale non cattura eventuali oscillazioni intermedie nella serie storica.

## Come eseguire il progetto

```bash
pip install -r requirements.txt
python src/fetch_data.py
python src/clean_data.py
python src/visualize.py
```

Oppure eseguire il notebook completo in `notebooks/01_analysis.ipynb`.