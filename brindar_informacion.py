# Brindar información
consulta = input("Ingrese nombre de artista, pelicula o serie: ").lower()

match consulta:
    case "inception":   
        print("Inception es una película de ciencia ficción dirigida por Christopher Nolan, estrenada en 2010.")
    case "the beatles":
        print("The Beatles fue una banda de rock británica formada en Liverpool en 1960.")
    case "rick and morty":
        print("Rick and Morty es una serie animada de ciencia ficción creada por Justin Roiland y Dan Harmon.")
    case "stranger things":
        print("Stranger Things es una serie de ciencia ficción y terror creada por los hermanos Duffer.")
    case "avengers":
        print("Avengers es una franquicia de películas de superhéroes dirigida por los hermanos Russo.")
    case _:
        print("Lo siento, no se encontro información.")
print("Información:", consulta)
