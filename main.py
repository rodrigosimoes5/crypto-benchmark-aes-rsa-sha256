import subprocess
import time

def run_script(script_name):
    print(f"Running {script_name}...")
    start_time = time.time()
    subprocess.run(["python", script_name])
    print(f"Finished {script_name} in {time.time() - start_time:.2f} seconds.\n")

if __name__ == "__main__":
    run_script("gerar.py")  # Generates CSV files
    run_script("plot_graphs.py")  # Generates plots
    run_script("generate_html.py")  # Opens the HTML page
