print("################# Gerenciador de Times ################\n")

teams = {}
done = False

# Função para listar times
def print_teams():
    print("Times Listados")
    for i, team in enumerate(teams.values()):
        print(f"{i+1}. {team['name']} ({len(team['players'])} jogadores)")

# Função para listar jogadores de um time
def print_team_players(team):
    print(f"Jogadores do {team['name']}")
    for i, player in enumerate(team['players']):
        print(f"{i+1}. {player}")

while not done:
    # Opçoes no programa


    print("1. Adicionar time")
    print("2. Remover time")
    print("3. Listar times")
    print("4. Adicionar jogador em um time")
    print("5. Remover jogador em um time")
    print("6. Listar jogadores de um time")
    print("7. Sair")


    choice = input(">")
    if choice == "1":
        team_name = input("Digite o nome do time: \n")
        teams[team_name] = {'name' : team_name, 'players' : []}
        print("Time adicionado! ")


    elif choice == "2":
        print_teams()
        team_num = int(input("Informe o numero do time que deseja remover: \n"))
        if team_num <= len(teams):
            team_name = list(teams.keys())[team_num -1]
            del teams[team_name]
            print("Time removido! ")
        else:
            print("Numero do time invalido!")
    elif choice == "3":
        print_teams()
    elif choice == "4":
        print_teams()
        team_num = int(input("Informe o numero do time que deseja adicionar o jogador: \n"))
        if team_num <= len(teams):
            team_name = list(teams.keys())[team_num -1]
            player_name = input("Digite o nome do jogador: \n")
            teams[team_name] ['players'].append(player_name)
            print("Jogador adicionado no time! ")
        else:
            print("Numero do time invalido!")

    elif choice == "5":
        print_teams()
        team_num = int(input("Informe o numero do time que deseja remover o jogador: \n"))
        if team_num <= len(teams):
            team_name = list(teams.keys())[team_num - 1]
            print_team_players(teams[team_name])
            player_num = int(input("Informe o número do jogador que deseja remover: \n"))
            if player_num <= len(teams[team_name]['players']):
                del teams[team_name]['players'][player_num-1]
                print("Jogador removido no time! ")
            else:
                 print("Numero do jogador invalido!")
        else:
            print("Numero do time invalido!")

    elif choice == "6":
        print_teams()
        team_num = int(input("Informe o numero do time que deseja Listar os jogadores: \n"))
        if team_num <= len(teams):
            team_name = list(teams.keys())[team_num - 1]
            print_team_players(teams[team_name])
        else:
            print("Numero do time invalido!")

    elif choice == "7":
        done = True
    else:
        print("Opção invalida!")