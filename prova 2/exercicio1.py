escola = "ETEC"
aluno = "Pedro Fogaça"
turma = "2ºDS"

largura = 40
linha = "*" * largura

print(linha)
print("*" + escola.center(largura - 2) + "*")
print("*" + aluno.center(largura - 2) + "*")
print("*" + turma.center(largura - 2) + "*")
print(linha)