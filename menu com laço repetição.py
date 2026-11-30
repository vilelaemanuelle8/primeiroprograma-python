nome = inupt("seu nome:")
idade = int(inupt("sua idade:"))

print(f"olá,{nome}!")
print(f"você tem{idade} anos.")
print(f"em 10 anos,terá {idade + 10}.")

contador = 1
while contador <= 5:
    print(f"contagem: {contador}")
    contador |+= 1
print("fim do loop!")
#loop infinito
while true:
    senha = input("digite a senha:")
    if senha == "123":
        print("acesso liberado!")
        break #break finaliza o loop
    else:
        print("senha incorreta.Tente novamente.")

while true:
    print("/n======MENU=====")
    print("digite 1 para somar 2 numeros/n"
          "digite 2 para verificar se o numero é par/n"
          "digite 0 para sair do loop"
          )
    escolha = int(input("escolha uma opção:"))

    if escolha ==1:
        n1 = int(input("digite o primeiro número:"))
        n2 = int(input("digite o segundo numero:"))
        print(f"A soma de {n1} + {n2} é : {n1+n2}")
        






