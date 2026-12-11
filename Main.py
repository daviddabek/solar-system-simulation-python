import pygame
from Body import Body
from Constants import WINDOW_WIDTH, WINDOW_HEIGHT, SCALE, TIME_STEP, CENTER_X, CENTER_Y, AU, TRAIL_LENGTH, MIN_SCALE, \
    MAX_SCALE
from Simulation import Simulation

pygame.init()

screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Solar System Simulator")
clock = pygame.time.Clock()
simulation = Simulation()

#Creating planets
#Each planet starts directly right of the Sun (positive X axis).
#Velocity is downward only (positive Y) → counter-clockwise orbit.

sun = Body(
    name="Sun",
    position_x=0, position_y=0,
    velocity_x=0, velocity_y=0,
    mass=1.989e30,
    radius=20, color=(255, 200, 0)
)

mercury = Body(
    name="Mercury",
    position_x=0.387 * AU, position_y=0,
    velocity_x=0, velocity_y=47_400,   # m/s
    mass=3.285e23,
    radius=3, color=(169, 169, 169)
)

venus = Body(
    name="Venus",
    position_x=0.723 * AU, position_y=0,
    velocity_x=0, velocity_y=35_020,
    mass=4.867e24,
    radius=6, color=(255, 198, 100)
)

earth = Body(
    name="Earth",
    position_x=1.0 * AU, position_y=0,
    velocity_x=0, velocity_y=29_783,
    mass=5.972e24,
    radius=6, color=(100, 149, 237)
)

mars = Body(
    name="Mars",
    position_x=1.524 * AU, position_y=0,
    velocity_x=0, velocity_y=24_077,
    mass=6.390e23,
    radius=4, color=(188, 74, 0)
)

jupiter = Body(
    name="Jupiter",
    position_x=5.203 * AU, position_y=0,
    velocity_x=0, velocity_y=13_060,
    mass=1.898e27,
    radius=12, color=(201, 144, 57)
)

saturn = Body(
    name="Saturn",
    position_x=9.537 * AU, position_y=0,
    velocity_x=0, velocity_y=9_690,
    mass=5.683e26,
    radius=10, color=(210, 180, 120)
)

uranus = Body(
    name="Uranus",
    position_x=19.19 * AU, position_y=0,
    velocity_x=0, velocity_y=6_800,
    mass=8.681e25,
    radius=8, color=(173, 216, 230)
)

neptune = Body(
    name="Neptune",
    position_x=30.07 * AU, position_y=0,
    velocity_x=0, velocity_y=5_430,
    mass=1.024e26,
    radius=8, color=(63, 84, 186)
)

for body in [sun, mercury, venus, earth, mars, jupiter, saturn, uranus, neptune]:
    simulation.add_body(body)

#--------- TRAIL BEHIND PLANETS ---------
from collections import deque
trails = {body.name: deque(maxlen=TRAIL_LENGTH) for body in simulation.bodies}

#Method that converts real-world metres to screen pixel coordinates.
def to_screen(x, y, scale):
    screen_x = int(x * scale + CENTER_X)
    screen_y = int(y * scale + CENTER_Y)
    return screen_x, screen_y

#--------- MAIN LOOP ---------

running = True
img = pygame.image.load("spaceImage.jpg")
img = pygame.transform.scale(img, (1400, 900))

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
                running = False

        # ── Zoom with scroll wheel ──────────────
        # MOUSEWHEEL fires once per scroll tick.
        # event.y is +1 for scroll up (zoom in), -1 for scroll down (zoom out).
        elif event.type == pygame.MOUSEWHEEL:
            if event.y > 0:
                SCALE *= 1.1  # zoom in 10% per scroll tick
            else:
                SCALE /= 1.1  # zoom out 10% per scroll tick
            # Clamp so you can't zoom past the useful limits
            SCALE = max(MIN_SCALE, min(MAX_SCALE, SCALE))



    simulation.update()

    #Recording each planet's current real-world position into its trail.
    #Doing this after update() so the trail follows the new position.
    for body in simulation.bodies:
        trails[body.name].append((body.position_x, body.position_y))

    screen.fill((0, 0, 0))
    screen.blit(img, (0, 0))

    # Draw trails before planets so planets appear on top
    for body in simulation.bodies:
        trail = trails[body.name]
        num_points = len(trail)

        for i, (tx, ty) in enumerate(trail):
            px, py = to_screen(tx, ty, SCALE)

            # Skip points that are off-screen to avoid pygame errors
            if not (-10 <= px <= WINDOW_WIDTH + 10 and -10 <= py <= WINDOW_HEIGHT + 10):
                continue

            # Fade: oldest point (i=0) is fully transparent, newest is fully opaque.
            # alpha goes from 0 → 255 across the trail length.
            alpha = int(255 * (i / max(num_points - 1, 1)))

            # Scale dot size: trail gets thinner towards the tail
            dot_size = max(1, int(body.radius * 0.4 * (i / max(num_points - 1, 1))))

            # pygame.draw.circle can't do alpha, so we use a small surface per dot.
            r, g, b = body.color
            dot_surface = pygame.Surface((dot_size * 2, dot_size * 2), pygame.SRCALPHA)
            pygame.draw.circle(dot_surface, (r, g, b, alpha), (dot_size, dot_size), dot_size)
            screen.blit(dot_surface, (px - dot_size, py - dot_size))

        # Draw planets on top of trails
        for body in simulation.bodies:
            px, py = to_screen(body.position_x, body.position_y, SCALE)
            if -body.radius <= px <= WINDOW_WIDTH + body.radius and \
                    -body.radius <= py <= WINDOW_HEIGHT + body.radius:
                pygame.draw.circle(screen, body.color, (px, py), body.radius)

    pygame.display.flip()

pygame.quit()
