# Conecta 4 - Agente Q-Learning

## Reglas del Juego

**Objetivo:**
Ser el primero en alinear 4 fichas del mismo color de forma consecutiva (horizontal, vertical o diagonal).

**Tablero:**
Cuadrícula de 7 columnas × 6 filas, colocada verticalmente.

**Cómo se juega:**
1. Los jugadores se turnan, uno con fichas rojas (Jugador 1) y otro con amarillas (Agente).
2. En cada turno, el jugador elige una columna (0-6) y deja caer su ficha hasta la posición más baja disponible.
3. No se puede colocar una ficha en una columna llena.
4. Se alternan los turnos hasta que alguien gane o el tablero se llene.

**Condiciones de victoria:**
Alinear exactamente 4 fichas propias en cualquiera de estas direcciones:
- Horizontal
- Vertical
- Diagonal

**Empate:**
Si el tablero se llena sin que nadie haya formado una línea de 4, la partida termina en empate.

## Cómo ejecutar el proyecto

1. Instalar dependencias requeridas (NumPy y Pygame):
   `pip install numpy`
   `pip install pygame`
2. Ejecutar el archivo deseado (entrenar.py para realizar el entrenamiento del agente o jugar.py para jugar contra el agente):
  Entrenamiento: `python entrenar.py`
  Juego: `python jugar.py`