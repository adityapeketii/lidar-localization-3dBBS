import open3d as o3d
import argparse
import os

def pcd_to_ply(pcd_path, ply_path=None):
    print(f"Loading PCD file: {pcd_path}")

    # Load the PCD
    pcd = o3d.io.read_point_cloud(pcd_path)

    # Default output file name
    if ply_path is None:
        ply_path = os.path.splitext(pcd_path)[0] + ".ply"

    # Write to PLY
    success = o3d.io.write_point_cloud(ply_path, pcd)
    
    if success:
        print(f"✅ Successfully saved: {ply_path}")
        print(f"Number of points: {len(pcd.points)}")
    else:
        print("❌ Failed to save PLY file.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Convert .pcd to .ply")
    parser.add_argument("pcd_file", help="Input .pcd file path")
    parser.add_argument("--out", help="Output .ply file path (optional)", default=None)
    args = parser.parse_args()

    pcd_to_ply(args.pcd_file, args.out)
