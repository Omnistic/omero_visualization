import config
config.load()

import keyring as kr
import numpy as np

from omero.gateway import BlitzGateway

class OmeroConnection:
    def __init__(self):
        self.conn = self.connect()

    def connect(self):
        conn = BlitzGateway(
            config.OMERO_USERNAME,
            kr.get_password(config.OMERO_SERVICENAME, config.OMERO_USERNAME),
            host=config.OMERO_HOSTNAME,
            port=config.OMERO_PORT,
            secure=True
        )
        conn.connect()
        conn.c.enableKeepAlive(60)
        return conn
    
    def get_image_from_id(self, image_id):
        image = self.conn.getObject("Image", image_id)
        dims = {
            "X": image.getSizeX(),
            "Y": image.getSizeY(),
            "Z": image.getSizeZ(),
            "C": image.getSizeC(),
            "T": image.getSizeT()
        }
        zct_list = [(z, c, t) 
                    for t in range(dims["T"])
                    for c in range(dims["C"])
                    for z in range(dims["Z"])]
        pixels = image.getPrimaryPixels()
        planes = list(pixels.getPlanes(zct_list))
        data = np.array(planes).reshape(dims["T"], dims["C"], dims["Z"], dims["Y"], dims["X"])
        order = ['T', 'C', 'Z', 'Y', 'X']
        
        return data, dims, order

    def disconnect(self):
        self.conn.close()