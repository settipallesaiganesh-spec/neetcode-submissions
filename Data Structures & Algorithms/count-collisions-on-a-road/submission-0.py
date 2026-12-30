
class Solution:
    def countCollisions(self, directions: str) -> int:
        # Remove cars that can escape without collision
        directions = directions.lstrip('L').rstrip('R')

        # Every remaining moving car will eventually collide
        collisions = 0

        for direction in directions:
            if direction != 'S':
                collisions += 1

        return collisions
        #time and space is O(n) and O(n) respectively
