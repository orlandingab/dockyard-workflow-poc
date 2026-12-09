# Dockyard

Exercício Python da POC. O módulo `dockyard.billing` expõe `cents_to_label` para formatar quantias em centavos. Use Python 3.12.

O módulo `dockyard.references` expõe `normalize_reference` para remover espaços
nas pontas e converter letras ASCII para maiúsculas em referências de envio.
A função aceita letras ASCII, dígitos de 0 a 9 e hífens, e lança `ValueError`
para referências vazias ou com outros caracteres.

```sh
python -m unittest discover -s tests -v
```
