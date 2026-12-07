from collections import deque
def roundRobin(processes, quantum):
    queue=deque(processes)
    time=0
    while queue:
        processes, burst=queue.popleft()
        if burst>quantum:
            time+=quantum
            burst-=quantum
            queue.append((processes,burst))
        else:
            time+=burst
            print(processes,"completed at",time)
processes = [
    ("P1", 10),
    ("P2", 5),
    ("P3", 8)
]
quantum = 3
roundRobin(processes, quantum)