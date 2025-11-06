class NeedleInsertion:
    def __init__(self):
        pass

    def execute(self, trajectory):
        for point in trajectory:
            print(f"Moving needle to {point}")
        print("Needle insertion simulation complete.")

if __name__ == "__main__":
    traj = [[0,0,0],[1,1,1]]
    simulator = NeedleInsertion()
    simulator.execute(traj)
