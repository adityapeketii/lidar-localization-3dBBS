import open3d as o3d

#Load the main map
map_pcd = o3d.io.read_point_cloud("/home/aditya-peketi/Documents/GitHub/lidar-localization-3dBBS/data/kitti-odometry/target/map.pcd")
map_pcd.paint_uniform_color([0, 0, 1])  # Blue

# Load a localized scan
scan_pcd = o3d.io.read_point_cloud("/home/aditya-peketi/Documents/GitHub/lidar-localization-3dBBS/data/kitti-odometry/source/000010.pcd")
scan_pcd.paint_uniform_color([1, 0, 0])  # Red

# o3d.visualization.draw_geometries([map_pcd, scan_pcd])
o3d.visualization.draw_geometries([map_pcd, scan_pcd])


# import open3d as o3d
# import numpy as np

# map_pcd = o3d.io.read_point_cloud("/home/aditya-peketi/Documents/GitHub/lidar-localization-3dBBS/data/kitti-odometry/target/map.pcd")
# points = np.asarray(map_pcd.points)

# z = points[:, 2]
# z_norm = (z - z.min()) / (z.max() - z.min() + 1e-9)

# colors = np.zeros((len(points), 3))
# colors[:, 2] = 1.0                      # Blue (constant)
# colors[:, 1] = 0.7 * z_norm             # Green varies with height
# colors[:, 0] = 0.2 * (1 - z_norm)       # Slight red tint for contrast

# map_pcd.colors = o3d.utility.Vector3dVector(colors)

# o3d.visualization.draw_geometries([map_pcd])

