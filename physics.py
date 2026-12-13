from celestial_body import Body
import math


G = 4 * math.pi**2

def calculate_acceleration(body:Body,other_body:Body):

    dx = other_body.pos[0] - body.pos[0]
    dy = other_body.pos[1] - body.pos[1]

    r = math.hypot(dx, dy)

    if r == 0:
        return (0.0, 0.0)


    accelation = G*(other_body.mass/r**2)

    ax = accelation * dx / r
    ay = accelation * dy / r

    return(ax,ay)


def calculate_acceleration_all(bodies):
    effected = []
    for body in bodies:
        total_acceleration = (0,0)
        for other_body in bodies:
            if body==other_body:
                continue
            temp = calculate_acceleration(body,other_body)
            total_acceleration = (total_acceleration[0]+temp[0],total_acceleration[1]+temp[1])
        effected.append(total_acceleration)
    return effected


def update_position(body, acceleration, dt):


    velocity_x = body.velocity[0]
    velocity_y = body.velocity[1]

    x_new = body.pos[0] + velocity_x * dt + 0.5 * acceleration[0] * dt**2
    y_new = body.pos[1] + velocity_y * dt + 0.5 * acceleration[1] * dt**2

    body.pos = (x_new,y_new)

    
def update_velocity(body, old_acceleration, new_acceleration, dt):
    vx =  body.velocity[0] + 0.5*(old_acceleration[0] +new_acceleration [0] ) *dt
    vy =  body.velocity[1] + 0.5*(old_acceleration[1] +new_acceleration [1] ) *dt

    body.velocity = (vx,vy)

def update(bodies, dt):

    accelation_list = calculate_acceleration_all(bodies)

    for i,celestial_body in enumerate(bodies):

        update_position(celestial_body,accelation_list[i],dt)

    new_accelation_list = calculate_acceleration_all(bodies)
    
    for i,celestial_body in enumerate(bodies):

        update_velocity(celestial_body,accelation_list[i],new_accelation_list[i],dt)






