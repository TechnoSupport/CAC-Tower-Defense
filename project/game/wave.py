class Wave:
    """
    Represents one wave of enemies.

    Each wave tracks:
    - total number of enemies
    - how many enemies have spawned
    - time between enemy spawns
    - timer for when the next enemy should spawn
    - whether all enemies have been spawned
    - whether the entire wave is finished
    """

    def __init__(self, interval, duration, enemies=30):
        """
        Runs whenever we create a new wave.

        Example:
        wave = Wave(interval=1.0, duration=60, enemies=30)

        interval:
        Time in seconds between enemy spawns.

        duration:
        Maximum amount of time the wave can last.

        enemies:
        Total number of enemies in the wave.
        """

        # Total enemies that this wave should spawn
        self.total_enemies = enemies

        # Number of enemies that have spawned so far
        self.spawned_enemies = 0

        # Time in seconds between enemy spawns
        self.interval = interval

        # Tracks time since the last enemy spawned
        self.spawn_timer = 0

        # Tracks total time since the wave started
        self.wave_timer = 0

        # Maximum duration of the wave
        self.duration = duration

        # True once every enemy in the wave has been spawned
        self.finished_spawning = False

        # True once the entire wave is finished
        self.finished = False


    def update(self, dt):
        """
        Updates the wave every frame.

        dt is the amount of time in seconds
        since the previous frame.
        """

        # If the wave is already finished,
        # don't update any timers.
        if self.finished:
            return

        # Increase total wave timer
        self.wave_timer += dt

        # Only increase spawn timer if enemies are still being spawned
        if not self.finished_spawning:
            self.spawn_timer += dt


    def should_spawn_enemy(self):
        """
        Returns True when enough time has passed
        to spawn another enemy.
        """

        # Don't spawn enemies if the wave is already over
        if self.finished:
            return False

        # Don't spawn enemies if all enemies have already spawned
        if self.finished_spawning:
            return False

        # Spawn once the interval has been reached
        if self.spawn_timer >= self.interval:
            return True

        return False


    def enemy_spawned(self):
        """
        Called whenever an enemy is spawned.

        It:
        - increases spawned_enemies
        - resets the spawn timer
        - checks if all enemies have spawned
        """

        # If we're already done spawning,
        # there is nothing to do.
        if self.finished_spawning:
            return

        self.spawned_enemies += 1

        # Reset timer for the next spawn
        self.spawn_timer = 0

        # If we've spawned all enemies,
        # stop spawning.
        if self.spawned_enemies >= self.total_enemies:
            self.finished_spawning = True

    def get_time_remaining(self):
        """
        Used for HUD, returns remaining time.
        """
        time_remaining = self.duration - self.wave_timer
        return time_remaining
    def check_finished(self, enemies_alive):
        """
        Ends the wave if either:
        - all enemies have spawned and none are alive
        - the wave duration has expired

        Existing enemies do not despawn when the duration ends.
        """

        # End because maximum duration was reached
        if self.wave_timer >= self.duration:
            self.finished = True
            return True

        # End because every enemy spawned and all are dead
        if self.finished_spawning and enemies_alive == 0:
            self.finished = True
            return True

        return False