import json
import random
import os

class QLearningAgent:
    def __init__(self, alpha=0.1, gamma=0.9, epsilon=0.1):
        self.q_table = {}
        self.alpha = alpha       # Tasa de aprendizaje
        self.gamma = gamma       # Factor de descuento
        self.epsilon = epsilon   # Tasa de exploración
        self.file_name = 'q_table.json'
        self.load_q_table()

    def get_q_value(self, state, action):
        if state not in self.q_table:
            self.q_table[state] = {str(a): 0.0 for a in range(7)}
        return self.q_table[state].get(str(action), 0.0)

    def choose_action(self, state, valid_moves, is_training=True):
        # Exploración
        if is_training and random.uniform(0, 1) < self.epsilon:
            return random.choice(valid_moves)
        
        # Explotación
        if state not in self.q_table:
            self.q_table[state] = {str(a): 0.0 for a in range(7)}
        
        q_values = [self.q_table[state][str(a)] for a in valid_moves]
        max_q = max(q_values)
        best_moves = [a for a in valid_moves if self.q_table[state][str(a)] == max_q]
        return random.choice(best_moves)

    def learn(self, state, action, reward, next_state, done, valid_next_moves):
        current_q = self.get_q_value(state, action)
        
        if done:
            max_next_q = 0.0
        else:
            if next_state not in self.q_table:
                self.q_table[next_state] = {str(a): 0.0 for a in range(7)}
            max_next_q = max([self.q_table[next_state][str(a)] for a in valid_next_moves]) if valid_next_moves else 0.0

        # Ecuación de Bellman
        new_q = current_q + self.alpha * (reward + self.gamma * max_next_q - current_q)
        self.q_table[state][str(action)] = new_q

    def save_q_table(self):
        with open(self.file_name, 'w') as f:
            json.dump(self.q_table, f)
            
    def load_q_table(self):
        if os.path.exists(self.file_name):
            with open(self.file_name, 'r') as f:
                self.q_table = json.load(f)