import sys
import subprocess

if len(sys.argv) < 2:
    print("Usage: main_launcher.exe [ga|bin|arc] <other args...>")
    sys.exit(1)

mode = sys.argv[1]
args = sys.argv[2:]

if mode == "ga":
    subprocess.run(["GA_solution.exe"] + args)
elif mode == "bin":
    subprocess.run(["bin_packing_ga.exe"] + args)
elif mode == "arc":
    subprocess.run(["arc_ga.exe"] + args)
else:
    print("Unknown mode. Use: ga, bin, or arc.")