# Dockyard

Exercício Python da POC. O módulo `dockyard.billing` expõe `cents_to_label` para formatar quantias em centavos. Use Python 3.12.

```python
from dockyard.billing import cents_to_label

print(cents_to_label(125))  # 1.25
print(cents_to_label(0))    # 0.00
```

Execute os testes a partir da raiz do repositório.

```sh
python -m unittest discover -s tests -v
```
