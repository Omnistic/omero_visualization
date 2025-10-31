import json

def load():
    with open("config.json", "r") as f:
        config = json.load(f)

    globals()["OMERO_HOSTNAME"] = config["omero"]["hostname"]
    globals()["OMERO_PORT"] = config["omero"]["port"]
    globals()["OMERO_SERVICENAME"] = config["omero"]["servicename"]
    globals()["OMERO_USERNAME"] = config["omero"]["username"]