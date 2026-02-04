word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")

meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "XD": "Un emoticono riendo que se usa en cosas graciosas",
            "Brainrot": "Son criaturas hechas por IA que se supone que dan risa pero en ves de eso son cringe y bodrio",
            "bodrio": "cuando algo no te agrada y opinas que es horrible y feo o tambien se usa como broma algunas veces",
            }
if word in meme_dict.keys():
    print (meme_dict[word])
else:
    print ("no se encontro la palabra")
