class UNet3D:
    def __init__(self, input_shape=(128,128,128), num_classes=2):
        self.input_shape = input_shape
        self.num_classes = num_classes

    def predict(self, volume):
        import numpy as np
        return np.zeros(self.input_shape, dtype=np.uint8)

if __name__ == "__main__":
    import numpy as np
    volume = np.random.rand(128,128,128)
    model = UNet3D()
    mask = model.predict(volume)
    print("Segmentation mask shape:", mask.shape)
