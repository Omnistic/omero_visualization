import config
config.load()

import napari
import plotly.express as px

from omeroconnection import OmeroConnection

if __name__ == "__main__":
    omco = OmeroConnection()

    image, dimensions, order = omco.get_image_from_id(27139)

    viewer = napari.Viewer()
    image_layer = viewer.add_image(
        image,
        channel_axis=order.index('C')
    )
    napari.run()

    omco.disconnect()