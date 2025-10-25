import matplotlib.pyplot as plt


def plot_costs(j_history: list[float], iters: int):
    plt.figure(figsize=(40, 25))
    plt.plot(range(iters), j_history)
    plt.title("Cost vs. iteration", fontsize=24)
    plt.xlabel("Iteration step", fontsize=18)
    plt.ylabel("Cost", fontsize=18)
    plt.grid(True)
    plt.ticklabel_format(style="plain", axis="both")
    plt.savefig("output_plots/cost_vs_iteration_step.png")
