import sys
from .generator import generate_component

def main():
    if len(sys.argv) < 2:
        print("Usage: streamlit-generate-component <component_name>")
        sys.exit(1)

    name = sys.argv[1]

    if not name.isidentifier():
        print("Error: component_name must be a valid Python identifier.")
        sys.exit(1)

    generate_component(name)