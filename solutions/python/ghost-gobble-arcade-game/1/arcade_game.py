def eat_ghost(power_pellet_archive, touching_ghost):
    return power_pellet_archive and touching_ghost
#define se o pac man come um fantasma
def score(touching_power_pellet, touching_dot):
    return touching_power_pellet or touching_dot
#define se o pac man pontua
def lose(active_power_pellet, touching_ghost):
    return touching_ghost and not active_power_pellet
#define se o pac man perde
def win(eat_all_dot, active_power_pellet, touching_ghost):
    return eat_all_dot and not lose(active_power_pellet, touching_ghost)
#define se o pac man vence
