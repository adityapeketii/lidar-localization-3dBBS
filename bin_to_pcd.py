import numpy as np, open3d as o3d, glob, os

input_dir = "/home/aditya-peketi/Downloads/01/velodyne"
output_dir = "velodyne_pcd"
os.makedirs(output_dir, exist_ok=True)

for f in sorted(glob.glob(f"{input_dir}/*.bin")):
    pts = np.fromfile(f, dtype=np.float32).reshape(-1,4)[:, :3]
    pcd = o3d.geometry.PointCloud(o3d.utility.Vector3dVector(pts))
    name = os.path.basename(f).replace(".bin",".pcd")
    o3d.io.write_point_cloud(f"{output_dir}/{name}", pcd)
