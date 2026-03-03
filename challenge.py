def sort(width, height, length, mass):
    # a package is bulky if its volume is 1,000,000 cm^3 or greater, or if any single dimension is 150 cm or more
    volume = width * height * length
    is_bulky = volume >= 1000000 or width >= 150 or height >= 150 or length >= 150
    
    # package is heavy if its mass is >=20 kg 
    is_heavy = mass >= 20

    # sorting logic based on the bulky and heavy criteria
    if is_bulky and is_heavy:
        return "REJECTED"
    
    if is_bulky or is_heavy:
        return "SPECIAL"
        
    return "STANDARD"
