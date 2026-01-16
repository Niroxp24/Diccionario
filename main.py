meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "GHOSTING": "dejar de responder a alguien sin explicación, sobre todo en citas o redes.",
            "GLOW UP":"mejora notable de apariencia o estilo, especialmente entre adolescentes y jóvenes.",
            "FOMO":"Sigla de “fear of missing out” (miedo a perderse algo). Temor a perderse experiencias o información.,
            "BURNOUT":"Agotamiento extremo por estrés laboral.",
            "STREAMER/STREAMING":"persona que transmite en vivo videojuegos, charlas, etc.; la acción de transmitir en vivo."
            "TRENDING":"Tema que está en tendencia en redes sociales."
            }

word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")

if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print("La palabra no se encuentra en el diccionario")
