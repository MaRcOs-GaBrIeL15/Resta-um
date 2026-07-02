import copy

matriz = [[" "," ","O"," ", " ", " ", " "],
          [" "," ","O"," ", " ", " ", " "],
          ["O"," "," "," ", "O", "O", " "],
          [" "," ","O"," ", " ", " ", " "],
          [" "," "," "," ", " ", " ", " "],
          [" "," "," "," ", " ", " ", " "],
          [" "," "," "," ", " ", " ", " "],
          [" "," "," "," ", " ", " ", " "],
          [" "," "," "," ", " ", " ", " "]]

def mostrarMatriz(matriz):
    print("====" * len(matriz))
    for x in range(len(matriz)):
        print(matriz[x])

def restaUm(matriz):
    total = 0;
    matrizAtual = copy.deepcopy(matriz);
    for x in range(len(matriz)):
      for y in range(len(matriz[x])):  
        if matriz[x][y] == "O":
            total += 1
            if(moveEVolta(matriz, matrizAtual, x, y, -1, 0) or moveEVolta(matriz, matrizAtual, x, y, 1, 0) 
            or moveEVolta(matriz, matrizAtual, x, y, 0, 1) or moveEVolta(matriz, matrizAtual, x, y, 0, -1)):
                return True
    if total == 1:
        mostrarMatriz(matrizAtual)
        return True
    return False

def moveEVolta(matriz, matrizAtual, x, y, moveX, moveY):
    if((y-2>=0 and moveY<0 or x-2>=0 and moveX<0 or y+1<len(matriz[0]) and moveY>0 or x+1<len(matriz) and moveX>0) and matriz[x+moveX][y+moveY] == "O" and matriz[x+(moveX*2)][y+(moveY*2)] == " "):
        matriz[x][y] = " "
        matriz[x+moveX][y+moveY] = " "
        matriz[x+(moveX*2)][y+(moveY*2)] = "O"
        if(restaUm(matriz)):
            mostrarMatriz(matrizAtual)
            return True
        matriz[x][y] = "O"
        matriz[x+moveX][y+moveY] = "O"
        matriz[x+(moveX*2)][y+(moveY*2)] = " "
                    
if restaUm(matriz):
    print("Resultado encontrado! Veja o caminho acima ^-^")
else:
    print("Não foi possivel encontrar um resultado. Ou não tem nada na matriz ;-;")