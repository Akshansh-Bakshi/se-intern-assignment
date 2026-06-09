from typing import List, Tuple

class EventScheduler:
    def can_attend_all(self, events: List[Tuple[int, int]]) -> bool:
        if not events:
            return True

        sorted_events = sorted(events, key=lambda x: x[0])
        
        for i in range(1, len(sorted_events)):
            if sorted_events[i][0] < sorted_events[i-1][1]:
                return False
        return True

    def min_rooms_required(self, events: List[Tuple[int, int]]) -> int:
        if not events:
            return 0
        starts = sorted([e[0] for e in events])
        ends = sorted([e[1] for e in events])

        start_ptr, end_ptr = 0, 0
        current_rooms = 0
        max_rooms = 0

        while start_ptr < len(events):
            if starts[start_ptr] < ends[end_ptr]:
                current_rooms += 1
                start_ptr += 1
            else:
                current_rooms -= 1
                end_ptr += 1
                
            max_rooms = max(max_rooms, current_rooms)

        return max_rooms