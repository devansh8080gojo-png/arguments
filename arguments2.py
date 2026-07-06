def heal_player(current_health, heal_amount):
    new_health = current_health + heal_amount
    return new_health

final_health = heal_player(80, 15)
print(f"Healed Health: {final_health}")