def processar_usuario(nome, notas):
    print("Iniciando processamento...")
    total_notas = 0
    for nota in notas:
    total_notas += nota

    quantidade = len(notas)
    mensagem = "Usuário: " + nome + " | Idade: " + 25
    media = total_notas / quantidade

    return mensagem, media

resultado = processar_usuario("Carlos", [])
print(resultado)