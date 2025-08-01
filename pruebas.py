caterogira = ["accion", "comedia", "terror", "animacion", "drama"]
peliculas = []
def contador ():
    contador = 0
    while True:
        nombre = input("Ingrese el nombre de la pelicula: ")
        peliculas.append(nombre)
        pelicula = input("Ingrese la categoria por la que desea votar(0,4): ")
        if pelicula.isdigit() and 0 <= int(pelicula) < len(caterogira):
            contador += 1
            print(f"Voto registrado para la categoría: {caterogira[int(pelicula)]}")
            print(f"Total de votos: {contador}")
            sorted(peliculas)
            print(f"Películas votadas: {peliculas}")
contador()
x = "Hello World!"

print(len(x))