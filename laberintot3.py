def imprime(mat):
  for f in range(len(mat)):
    fila_visual = []
    for c in range(len(mat[0])):
      if f == 0 and c == 0:
        fila_visual.append(" 🧀 ")
      elif f == len(mat)-1 and c == 0:
        fila_visual.append(" 🚪 ")
      elif mat[f][c] == 1:
        fila_visual.append(" 🐀 ")
      else:
        fila_visual.append(f"{lab[f][c]:3d} ")
    print("".join(fila_visual))
  print()

def valido(lab, res, f, c, vidas):
  if f < 0 or f >= len(lab):
    return False
  if c < 0 or c >= len(lab[0]):
    return False
  if lab[f][c] == 0:
    return False
  if res[f][c] == 1:
    return False
  nueva_vida = vidas #variable para validar cuantas vidas se tiene
  if lab[f][c] == -1:
    nueva_vida -= 1
  elif lab[f][c] == -2:
    nueva_vida -= 2
  if nueva_vida <= 0:
    return False
  return True

def sollab(lab, res, f, c, vidas, vidas_iniciales): #vidas iniciales es para saber el total de vidas del raton al incio
  if f == 0 and c == 0:
    if lab[f][c] != 0:
      res[f][c] = 1
      imprime(res)
      print(f"Vidas iniciales: {vidas_iniciales}")
      print(f"Vidas restantes: {vidas}")
      return True
    else:
      return False
  else:
    if valido(lab, res, f, c, vidas):
      nueva_vida = vidas #variable para validar cuantas vidas se tiene
      if lab[f][c] == -1:
        nueva_vida -= 1
      elif lab[f][c] == -2:
        nueva_vida -= 2
      res[f][c] = 1
      imprime(res)
      if sollab(lab, res, f-1, c, nueva_vida, vidas_iniciales): return True
      elif sollab(lab, res, f, c+1, nueva_vida, vidas_iniciales): return True
      elif sollab(lab, res, f+1, c, nueva_vida, vidas_iniciales): return True
      elif sollab(lab, res, f, c-1, nueva_vida, vidas_iniciales): return True
      else:
        res[f][c] = 0
        return False
    else:
      return False

lab = [
  [ 1,  1,  1,  1,  0,  1,  1,  1,  1],
  [-2,  0,  0, -1,  0,  1,  0,  1,  0],
  [ 1,  1,  0,  1,  1,  1,  0,  1,  0],
  [ 0,  1,  0, -1,  0,  0,  0, -1,  0],
  [ 1,  1,  1,  1,  1,  1,  1,  1,  0],
  [-1,  0,  0,  0,  0,  0,  0,  1,  1],
  [ 1,  1,  1,  1, -1,  1,  1,  1,  0],
  [ 1,  0,  0,  1,  0,  1,  0,  1,  0],
  [ 1,  1, -1,  1,  1,  1,  0,  1,  1]
]

res = [[0 for _ in range(9)] for _ in range(9)]

print("Laberinto original:")
imprime(lab)

if sollab(lab, res, 8, 0, 3, 3):
  print("Salio del laberinto")
else:
  print("No hay salida")