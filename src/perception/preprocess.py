def normalize_volume(volume):
    volume = volume.astype('float32')
    volume -= volume.min()
    volume /= (volume.max() + 1e-8)
    return volume

if __name__ == "__main__":
    import numpy as np
    volume = np.random.randint(0, 256, (128,128,128))
    norm_volume = normalize_volume(volume)
    print("Normalized volume min/max:", norm_volume.min(), norm_volume.max())
