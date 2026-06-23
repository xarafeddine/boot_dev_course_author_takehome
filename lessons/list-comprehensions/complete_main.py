def get_weapon_upgrades(levels):
    """Return two lists using list comprehensions.

    Returns:
        tuple: (
            upgraded_levels: levels increased by 10,
            high_grade_levels: levels greater than 5
        )
    """
    upgraded_levels = [level + 10 for level in levels]
    high_grade_levels = [level for level in levels if level > 5]
    return upgraded_levels, high_grade_levels
