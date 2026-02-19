from datetime import datetime, timedelta

class MissionTime:
    """
    Core mission clock used everywhere.
    """

    def __init__(self, start_time=None):

        if start_time is None:
            self.epoch = datetime.utcnow()
        else:
            self.epoch = start_time

        self.sim_time = 0.0      # seconds
        self.time_scale = 1.0    # realtime

    # advance simulation
    def step(self, dt):

        self.sim_time += dt * self.time_scale

    # current UTC time
    def utc(self):

        return self.epoch + timedelta(seconds=self.sim_time)

    # change time speed
    def set_time_scale(self, scale):

        self.time_scale = scale

    def seconds(self):
        return self.sim_time
