
import random

class CombatSystem:
    def __init__(self):
        pass
    
    def calculate_damage(self, attacker, defender, weapon=None):
        """Calcula el daño de un ataque"""
        # Fórmula básica de Fire Emblem
        if weapon and weapon.get('type') == 'magic':
            damage = attacker.magic + (weapon.get('might', 0)) - defender.resistance
        else:
            damage = attacker.strength + (weapon.get('might', 0) if weapon else 0) - defender.defense
        
        return max(0, damage)  # No daño negativo
    
    def calculate_hit_rate(self, attacker, defender, weapon=None):
        """Calcula la probabilidad de golpear"""
        weapon_hit = weapon.get('hit', 80) if weapon else 80
        hit_rate = weapon_hit + (attacker.skill * 2) + (attacker.luck // 2)
        avoid_rate = (defender.speed * 2) + defender.luck
        
        return max(0, min(100, hit_rate - avoid_rate))
    
    def calculate_critical(self, attacker, defender, weapon=None):
        """Calcula la probabilidad de golpe crítico"""
        weapon_crit = weapon.get('crit', 0) if weapon else 0
        crit_rate = weapon_crit + (attacker.skill // 2)
        crit_avoid = defender.luck
        
        return max(0, min(100, crit_rate - crit_avoid))
    
    def calculate_attack_speed(self, unit, weapon=None):
        """Calcula la velocidad de ataque (para dobles)"""
        weight = weapon.get('weight', 0) if weapon else 0
        con = getattr(unit, 'constitution', 5)
        
        if weight > con:
            return unit.speed - (weight - con)
        return unit.speed
    
    def can_double_attack(self, attacker, defender, weapon=None):
        """Determina si el atacante puede hacer doble ataque"""
        attacker_speed = self.calculate_attack_speed(attacker, weapon)
        defender_speed = self.calculate_attack_speed(defender)
        
        return attacker_speed >= defender_speed + 4
    
    def resolve_combat(self, attacker, defender, weapon=None):
        """Resuelve un combate completo"""
        results = {
            'attacker_hits': [],
            'defender_hits': [],
            'attacker_doubles': False,
            'defender_doubles': False,
            'attacker_died': False,
            'defender_died': False
        }
        
        # Calcular stats
        hit_rate = self.calculate_hit_rate(attacker, defender, weapon)
        crit_rate = self.calculate_critical(attacker, defender, weapon)
        damage = self.calculate_damage(attacker, defender, weapon)
        
        # Ataque del atacante
        if random.randint(1, 100) <= hit_rate:
            if random.randint(1, 100) <= crit_rate:
                damage *= 3  # Golpe crítico
            defender.take_damage(damage)
            results['attacker_hits'].append(damage)
        
        # Contraataque si el defensor sigue vivo
        if defender.alive:
            defender_hit_rate = self.calculate_hit_rate(defender, attacker)
            defender_crit_rate = self.calculate_critical(defender, attacker)
            defender_damage = self.calculate_damage(defender, attacker)
            
            if random.randint(1, 100) <= defender_hit_rate:
                if random.randint(1, 100) <= defender_crit_rate:
                    defender_damage *= 3
                attacker.take_damage(defender_damage)
                results['defender_hits'].append(defender_damage)
        
        # Verificar dobles
        if self.can_double_attack(attacker, defender, weapon):
            results['attacker_doubles'] = True
            if attacker.alive and defender.alive:
                # Segundo ataque
                if random.randint(1, 100) <= hit_rate:
                    if random.randint(1, 100) <= crit_rate:
                        damage *= 3
                    defender.take_damage(damage)
                    results['attacker_hits'].append(damage)
        
        if self.can_double_attack(defender, attacker):
            results['defender_doubles'] = True
            if attacker.alive and defender.alive:
                # Segundo contraataque
                defender_damage = self.calculate_damage(defender, attacker)
                if random.randint(1, 100) <= defender_hit_rate:
                    if random.randint(1, 100) <= defender_crit_rate:
                        defender_damage *= 3
                    attacker.take_damage(defender_damage)
                    results['defender_hits'].append(defender_damage)
        
        # Resultados finales
        results['attacker_died'] = not attacker.alive
        results['defender_died'] = not defender.alive
        
        return results