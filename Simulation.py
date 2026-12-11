#Simulation class manages all the bodies and updates their motion each timestep.
from Constants import TIME_STEP
from Physics import calculate_gravitational_force

class Simulation:

    #Constructor creates an empty list of bodies.
    def __init__(self):
        self.bodies = []

    #Method for adding bodies to the list.
    def add_body(self, body):
        self.bodies.append(body)

    #Method for calculating gravitational forces, updating
    # velocities and positions for each frame.
    #Main loop calls this method repeatedly.
    def update(self):
        for body in self.bodies:

            #Resetting force accumulators as each body
            # may experience gravity from multiple other bodies.
            total_force_x = 0
            total_force_y = 0

            #Comapres with every other appropriate body
            for other_body in self.bodies:

                #Avoids body applying gravity to itself.
                if body is other_body:
                    continue

                force_x, force_y = calculate_gravitational_force(body, other_body)

                total_force_x += force_x
                total_force_y += force_y

            #Calculating how fast velocity changes by rearranging Newton's First Law
            acceleration_x = total_force_x / body.mass
            acceleration_y = total_force_y / body.mass

            #Updating velocity using the calculated acceleration
            body.velocity_x += acceleration_x * TIME_STEP
            body.velocity_y += acceleration_y * TIME_STEP

        for body in self.bodies:
            body.update_position(TIME_STEP)

