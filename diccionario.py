meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "XD" : "se usa para ter minar una oracion de forma sarcastica",
            "TIO SOY BAUTISTA" : "se usa para decir que hiso algo bobo o que estonto"
            "MANO" : "se usa para decir a los amigos"
            }


print("palabras disponibles",meme_dict.keys())
word = input("escribe la palabra que no entiendas : ).upper()
if word in meme_dict.keys():
    print("significado",meme_dict[word])
else:
    print('Esta palabra aun no esta disponible')           
