def criar_playlist(nome_playlist, *musicas):
    total= len(musicas)
    print(f"#PlayList: {nome_playlist}")
    for i, musica in enumerate(musicas, start=1):
        print(f"{i}. {musica}")
    return total

total_m= criar_playlist("Viagem Sp","Bohemian Rhapsody","Hotel California")
print(f"Total: {total_m}")
