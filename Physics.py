import math
from Constants import GRAVITATIONAL_CONSTANT

def calculate_gravitational_force(body1, body2):
    #Direction between two bodies calculation
    dx = body2.position_x - body1.position_x
    dy = body2.position_y - body1.position_y

    #Radius between two bodies calculation (Pythagoras Theorem)
    radius = math.sqrt(dx ** 2 + dy ** 2)

    #Validation (if radius is zero, return zero, don't divide-by-zero)
    if radius == 0:
        return 0

    #Core Force calculation (F = G * m1 * m2 / r**2)
    force = GRAVITATIONAL_CONSTANT * ((body1.mass * body2.mass) / (radius ** 2))

    #Direction Vector calculation (unit_vector = direction/radius)
    unit_vector_x = dx / radius
    unit_vector_y = dy / radius

    #Multiplying direction by force
    force_x = force * unit_vector_x
    force_y = force * unit_vector_y
    return force_x, force_y

