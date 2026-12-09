# Dockyard

Exercício Python da POC. O módulo `dockyard.billing` expõe `cents_to_label` para formatar quantias em centavos. Use Python 3.12.

O módulo `dockyard.label_checks` expõe `invalid_label_reason` para indicar o motivo da invalidez de uma etiqueta após remover espaços nas pontas.

```sh
python -m unittest discover -s tests -v
```
