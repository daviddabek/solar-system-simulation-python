class Body:
    def __init__(self, name, position_x, position_y,
                 velocity_x, velocity_y, mass, radius, color):
        self.name = name
        self.position_x = position_x
        self.position_y = position_y
        self.velocity_x = velocity_x
        self.velocity_y = velocity_y
        self.mass = mass
        self.radius = radius
        self.color = color

        #store orbit history for drawing trails later
        self.orbit_positions = []


    #Updates position of planets using velocity and time step.
    def update_position(self, time_step):
        self.position_x += self.velocity_x * time_step
        self.position_y += self.velocity_y * time_step