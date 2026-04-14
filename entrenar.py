import random
from env import Connect4Env
from agent import QLearningAgent

def train(episodes, epsilon):
    env = Connect4Env()
    agent = QLearningAgent(epsilon=epsilon)
    
    print(f"Iniciando entrenamiento de {episodes} episodios (epsilon={epsilon})...")
    wins = 0
    
    for e in range(episodes):
        state = env.reset()
        done = False
        
        while not done:
            # --- Turno Oponente Aleatorio (Jugador 1) ---
            valid_moves = env.get_valid_moves()
            action = random.choice(valid_moves)
            next_state, reward, done = env.step(action, 1)
            
            if done:
                # El agente perdió, se le castiga
                agent.learn(state, last_action, -1.0, next_state, done, [])
                break
            
            # --- Turno de la IA (Jugador -1) ---
            valid_moves = env.get_valid_moves()
            action = agent.choose_action(next_state, valid_moves, is_training=True)
            new_state, reward, done = env.step(action, -1)
            
            # El agente aprende de su propia acción
            agent.learn(next_state, action, reward, new_state, done, env.get_valid_moves())
            state = new_state
            last_action = action
            
            if done and reward == 1.0:
                wins += 1

        # Imprimir progreso cada 10%
        if (e + 1) % (episodes // 10) == 0:
            print(f"Progreso: {e + 1}/{episodes} partidas completadas.")

    # Guardar la tabla al terminar
    agent.save_q_table()
    print(f"\n¡Entrenamiento finalizado!")
    print(f"La IA ganó {wins} de {episodes} partidas contra el jugador aleatorio.")
    print("El archivo 'q_table.json' ha sido actualizado.")

if __name__ == "__main__":
    print("--- MODO ENTRENAMIENTO ---")
    try:
        eps = int(input("¿Cuántos episodios deseas simular? (ej. 10000): "))
        eps_val = float(input("¿Valor de exploración Epsilon? (ej. 0.2): "))
        train(eps, eps_val)
    except ValueError:
        print("Por favor, ingresa valores numéricos válidos.")