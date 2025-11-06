class RLPlanner:
    def __init__(self):
        self.q_table = {}

    def refine_trajectory(self, traj):
        return traj

if __name__ == "__main__":
    traj = [[0,0,0],[1,1,1]]
    rl = RLPlanner()
    refined = rl.refine_trajectory(traj)
    print("Refined trajectory:", refined)
