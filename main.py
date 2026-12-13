import pygame
import math

import celestial_body
import physics


# -------------------------
# Pygame initialization
# -------------------------

pygame.init()

screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
pygame.display.set_caption("Solar System Simulator")

clock = pygame.time.Clock()

width, height = screen.get_size()

running = True


# -------------------------
# Simulation settings
# -------------------------

FIXED_DT = 1.0 / 365.0
TIME_SCALE = 0.1

PIXELS_PER_AU = 300
ZOOM = 0.1

# Initialize accumulated simulation time
accumulator = 0.0


# -------------------------
# Coordinate conversion
# -------------------------

def world_to_screen(pos):

    screen_x = width // 2 + pos[0] * PIXELS_PER_AU * ZOOM
    screen_y = height // 2 - pos[1] * PIXELS_PER_AU * ZOOM

    return (int(screen_x), int(screen_y))


# -------------------------
# Celestial bodies
# -------------------------

sun = celestial_body.Body(
    "Sun",
    (0.0, 0.0),
    (0.0, 0.0),
    60,
    1.0,
    (255, 220, 0)
)

mercury = celestial_body.Body(
    "Mercury",
    (0.387, 0.0),
    (0.0, 10.04),
    4,
    0.000000166,
    (160, 160, 160)
)

venus = celestial_body.Body(
    "Venus",
    (0.723, 0.0),
    (0.0, 7.38),
    7,
    0.000002447,
    (230, 190, 130)
)

earth = celestial_body.Body(
    "Earth",
    (1.0, 0.0),
    (0.0, 6.28),
    9,
    0.000003003,
    (0, 100, 255)
)

mars = celestial_body.Body(
    "Mars",
    (1.524, 0.0),
    (0.0, 5.08),
    6,
    0.000000323,
    (255, 80, 40)
)

jupiter = celestial_body.Body(
    "Jupiter",
    (5.203, 0.0),
    (0.0, 2.75),
    20,
    0.0009543,
    (210, 170, 130)
)

saturn = celestial_body.Body(
    "Saturn",
    (9.537, 0.0),
    (0.0, 2.03),
    17,
    0.0002857,
    (220, 200, 150)
)

uranus = celestial_body.Body(
    "Uranus",
    (19.191, 0.0),
    (0.0, 1.43),
    12,
    0.00004365,
    (130, 220, 220)
)

neptune = celestial_body.Body(
    "Neptune",
    (30.07, 0.0),
    (0.0, 1.14),
    12,
    0.00005149,
    (50, 80, 220)
)

bodies = [
    sun,
    mercury,
    venus,
    earth,
    mars,
    jupiter,
    saturn,
    uranus,
    neptune
]

def draw_sun_glow(surface, position, radius):

    glow_surface = pygame.Surface(
        (radius * 8, radius * 8),
        pygame.SRCALPHA
    )

    center = (radius * 4, radius * 4)

    # Draw multiple layers of glow
    for i in range(8, 0, -1):

        glow_radius = radius * i // 2

        alpha = int(12 + (8 - i) * 3)

        pygame.draw.circle(
            glow_surface,
            (255, 150, 0, alpha),
            center,
            glow_radius
        )

    surface.blit(
        glow_surface,
        (position[0] - radius * 4, position[1] - radius * 4)
    )
# -------------------------
# Main loop
# -------------------------

while running:

    # Real elapsed time in seconds
    frame_time = clock.tick(60) / 1000.0

    # Limit large frame delays
    frame_time = min(frame_time, 0.25)

    # Convert real time into simulated years
    accumulator += frame_time * TIME_SCALE

    # Handle events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                running = False

    # -------------------------
    # Physics updates
    # -------------------------

    while accumulator >= FIXED_DT:

        physics.update(bodies, FIXED_DT)

        accumulator -= FIXED_DT

    # -------------------------
    # Rendering
    # -------------------------

    screen.fill((0, 0, 0))
# -------------------------
# Rendering
# -------------------------

    screen.fill((0, 0, 0))

    for body in bodies:

        screen_pos = world_to_screen(body.pos)

        radius = max(1, int(body.radius * ZOOM))

        # Draw glow behind the Sun
        if body.name == "Sun":
            draw_sun_glow(screen, screen_pos, radius)

        pygame.draw.circle(
            screen,
            body.color,
            screen_pos,
            radius
        )


    pygame.display.flip()


# -------------------------
# Cleanup
# -------------------------

pygame.quit()
