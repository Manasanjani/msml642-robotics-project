class IKPlanner:
    def __init__(self):
        pass

    def plan_trajectory(self, start, target):
        return [start, target]

if __name__ == "__main__":
    planner = IKPlanner()
    traj = planner.plan_trajectory([0,0,0], [1,1,1])
    print("Planned trajectory:", traj)
