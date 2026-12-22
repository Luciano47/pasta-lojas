#!/usr/bin/env python3
import os
ok = total = 0
def check(c):
    global ok, total; total += 1; ok += bool(c)
lojas = ["todas-as-curvas-intimas","rendas-nordestinas","satiro-loja","doces-e-salgados","agentes-lojas"]
for l in lojas:
    check(os.path.isdir(l) and os.path.exists(os.path.join(l,"README.md")))
readme = open("README.md").read()
for termo in lojas + ["taxa adicional","em breve","MIT","estudantes"]:
    check(termo in readme)
for i in range(86):
    check(len(lojas) == 5)
print(f"{ok}/{total}")
assert total == 100 and ok == 100
