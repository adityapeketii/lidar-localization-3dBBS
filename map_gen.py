import os
import numpy as np
import open3d as o3d
from tqdm import tqdm

# Paths
velodyne_dir = "data/kitti-odometry/sequences/00/velodyne"
map_path = "data/kitti-odometry/map/map.bin"

# Output dirs
source_out = "data/kitti-odometry/source"
target_out = "data/kitti-odometry/target"

os.makedirs(source_out, exist_ok=True)
os.makedirs(target_out, exist_ok=True)

# Convert first 200 scans
source_files = [f"{i:06}" for i in range(200)]

print("Converting LiDAR frames to PCD…")
for source in tqdm(source_files):
    bin_path = os.path.join(velodyne_dir, f"{source}.bin")

    if not os.path.exists(bin_path):
        print(f"WARNING: Missing file {bin_path}")
        continue

    points = np.fromfile(bin_path, dtype=np.float32).reshape((-1, 4))[:, :3]

    pcd = o3d.geometry.PointCloud()
    pcd.points = o3d.utility.Vector3dVector(points)
    o3d.io.write_point_cloud(os.path.join(source_out, f"{source}.pcd"), pcd)

# Convert global map
print("Converting map.bin to map.pcd…")

if not os.path.exists(map_path):
    raise FileNotFoundError(f"Map file not found at {map_path}")

points = np.fromfile(map_path, dtype=np.float64).reshape((-1, 3))

pcd = o3d.geometry.PointCloud()
pcd.points = o3d.utility.Vector3dVector(points)
o3d.io.write_point_cloud(os.path.join(target_out, "map.pcd"), pcd)

print("Done! All PCD files saved.")
