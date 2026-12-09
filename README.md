# Dockyard

Exercício Python da POC. O módulo `dockyard.billing` expõe `cents_to_label` para formatar quantias em centavos. Use Python 3.12.

O módulo `dockyard.totals` expõe `sum_cents` para somar um iterável de quantias inteiras em centavos. Um iterável vazio retorna zero.

```sh
python -m unittest discover -s tests -v
```
