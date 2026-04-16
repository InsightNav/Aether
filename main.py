import argparse
from api import *
from ui import *
from utils import get_my_location

def main():
    parser = argparse.ArgumentParser(prog="aether")
    args = parser.parse_args()

    show_logo()

    iss = get_iss_location()
    astros = get_astronauts()
    apod = get_apod()
    events = get_events()

    show_dashboard(iss, astros, events)
    show_apod(apod)


if __name__ == "__main__":
    main()