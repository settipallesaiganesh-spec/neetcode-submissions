class MyCalendar:

    def __init__(self):
        self.events = []

    def book(self, startTime: int, endTime: int) -> bool:

        for start, end in self.events:
            # Check for overlap
            if startTime < end and endTime > start:
                return False

        # No overlap, book the event
        self.events.append((startTime, endTime))
        return True
        #time and space is O(n) and O(n) respectively