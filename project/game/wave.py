class Wave:
    """
    Represents one wave of enemies.

    A wave contains multiple enemy groups.

    Each group can have:
    - enemy type
    - amount to spawn
    - interval between spawns
    - delay before moving to the next group
    """

    def __init__(self, duration, enemy_data):

        self.duration = duration
        self.enemy_data = enemy_data

        # Total amount of enemies in this wave
        self.total_enemies = sum(group["count"] for group in enemy_data)
        self.enemies_alive = self.total_enemies
        # Total spawned across the entire wave
        self.spawned_enemies = 0

        # Which enemy group we're currently spawning
        self.current_group_index = 0

        # How many enemies from the current group have spawned
        self.spawned_in_group = 0

        # Time since the last enemy spawned
        self.spawn_timer = 0

        # Total wave timer
        self.wave_timer = 0

        # Delay between groups
        self.delay_timer = 0
        self.current_delay = 0
        self.waiting_for_next_group = False

        self.finished_spawning = False
        self.finished = False

    def update(self, dt):
        """
        Updates all wave timers.
        """

        if self.finished:
            return

        self.wave_timer += dt

        if self.finished_spawning:
            return

        # If we're waiting between enemy groups
        if self.waiting_for_next_group:
            self.delay_timer += dt

        else:
            self.spawn_timer += dt

    def get_enemy_to_spawn(self):
        """
        Returns an enemy ID when an enemy should spawn.

        Example:
        "basic"
        "freezer"

        Returns None if nothing should spawn yet.
        """

        if self.finished:
            return None

        if self.finished_spawning:
            return None

        # Make sure the group exists
        if self.current_group_index >= len(self.enemy_data):
            self.finished_spawning = True
            return None

        # Handle delay between groups
        if self.waiting_for_next_group:

            if self.delay_timer < self.current_delay:
                return None

            # Delay is finished
            self.waiting_for_next_group = False
            self.delay_timer = 0
            self.spawn_timer = 0

        current_group = self.enemy_data[self.current_group_index]

        # First enemy of a group can spawn immediately
        if self.spawned_in_group == 0:
            return current_group["enemy"]

        # Remaining enemies use the group's interval
        if self.spawn_timer >= current_group["interval"]:
            return current_group["enemy"]

        return None

    def enemy_spawned(self):
        """
        Called after main.py successfully spawns the enemy.
        """

        if self.finished_spawning:
            return

        current_group = self.enemy_data[self.current_group_index]

        self.spawned_enemies += 1
        self.spawned_in_group += 1

        # Restart interval timer
        self.spawn_timer = 0

        # Check if current group is complete
        if self.spawned_in_group >= current_group["count"]:

            delay_after = current_group.get("delay_after", 0)

            # Move to next group
            self.current_group_index += 1
            self.spawned_in_group = 0

            # Check whether there are any groups left
            if self.current_group_index >= len(self.enemy_data):
                self.finished_spawning = True
                return

            # Wait before next group if needed
            if delay_after > 0:
                self.waiting_for_next_group = True
                self.current_delay = delay_after
                self.delay_timer = 0

    def get_time_remaining(self):
        """
        Returns remaining wave time.
        """

        return max(0, self.duration - self.wave_timer)

    def enemy_dead(self):
        self.enemies_alive -= 1

    def check_finished(self):
        """
        Wave ends when:

        - duration expires

        OR

        - all enemies have spawned
        - and no enemies remain alive
        """

        if self.wave_timer >= self.duration:
            self.finished = True
            return True

        if self.finished_spawning and self.enemies_alive == 0:
            self.finished = True
            return True

        return False
