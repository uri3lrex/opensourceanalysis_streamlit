from memory_profiler import profile
from streamlit.runtime.scriptrunner import script_runner  # example module

@profile
def run_main():
    # Replace this with a call to whatever you want to test
    script_runner.run_script("_init_.py")

if __name__ == "__main__":
    run_main()
