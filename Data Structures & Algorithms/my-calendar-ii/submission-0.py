class MyCalendarTwo:

    def __init__(self):
        self.events = []
        self.overlaps = []

    def book(self, startTime: int, endTime: int) -> bool:

        # Check if the new event creates a triple booking
        for start, end in self.overlaps:
            if startTime < end and endTime > start:
                return False

        # Find overlaps with existing events
        for start, end in self.events:
            if startTime < end and endTime > start:
                self.overlaps.append((
                    max(startTime, start),
                    min(endTime, end)
                ))

        # Book the event
        self.events.append((startTime, endTime))

        return True
        #time and space is O(n) and O(n^2) respectively