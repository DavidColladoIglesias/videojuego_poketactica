# src/map/pathfinding.py
from collections import deque
import heapq

class Pathfinder:
    def __init__(self, grid_width, grid_height, terrain_cost):
        self.grid_width = grid_width
        self.grid_height = grid_height
        self.terrain_cost = terrain_cost  # Matriz de costos por terreno
        
    def find_path(self, start, goal, unit):
        """Algoritmo A* para encontrar el camino más corto"""
        open_set = []
        heapq.heappush(open_set, (0, start))
        came_from = {}
        g_score = {start: 0}
        f_score = {start: self.heuristic(start, goal)}
        
        while open_set:
            current = heapq.heappop(open_set)[1]
            
            if current == goal:
                return self.reconstruct_path(came_from, current)
            
            for neighbor in self.get_neighbors(current):
                # Calcular costo de movimiento
                terrain = self.terrain_cost[neighbor[1]][neighbor[0]]
                move_cost = self.get_move_cost(terrain, unit)
                
                tentative_g = g_score[current] + move_cost
                
                if neighbor not in g_score or tentative_g < g_score[neighbor]:
                    if tentative_g <= unit.movement:  # No exceder movimiento máximo
                        came_from[neighbor] = current
                        g_score[neighbor] = tentative_g
                        f_score[neighbor] = tentative_g + self.heuristic(neighbor, goal)
                        heapq.heappush(open_set, (f_score[neighbor], neighbor))
        
        return []  # No se encontró camino
    
    def heuristic(self, a, b):
        """Distancia Manhattan"""
        return abs(a[0] - b[0]) + abs(a[1] - b[1])
    
    def get_neighbors(self, pos):
        """Obtiene vecinos adyacentes (4 direcciones)"""
        x, y = pos
        neighbors = []
        for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < self.grid_width and 0 <= ny < self.grid_height:
                neighbors.append((nx, ny))
        return neighbors
    
    def get_move_cost(self, terrain, unit):
        """Obtiene costo de movimiento según terreno y unidad"""
        # Diferentes tipos de terreno tienen diferentes costos
        terrain_costs = {
            'plain': 1,
            'forest': 2,
            'mountain': 3,
            'water': 99,  # Infranqueable para la mayoría
            'wall': 99
        }
        
        # Unidades voladoras ignoran ciertos terrenos
        if unit.unit_type == 'flier':
            if terrain in ['water', 'mountain']:
                return 1
        
        return terrain_costs.get(terrain, 1)
    
    def reconstruct_path(self, came_from, current):
        """Reconstruye el camino desde el diccionario came_from"""
        path = [current]
        while current in came_from:
            current = came_from[current]
            path.append(current)
        path.reverse()
        return path