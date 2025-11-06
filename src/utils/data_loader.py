def load_mri(file_path):
    import numpy as np
    print(f"Loading MRI file from {file_path}")
    return np.random.rand(128,128,128)

if __name__ == "__main__":
    volume = load_mri("data/sample_mri.nii")
    print("Loaded volume shape:", volume.shape)
