import numpy as np

def load_kitti_poses(file_path):
    poses = []

    with open(file_path, 'r') as f:
        for line in f:
            values = np.fromstring(line, sep=' ')
            T = np.eye(4)
            T[:3, :] = values.reshape(3, 4)
            poses.append(T)

    return np.array(poses)

poses = load_kitti_poses("poses/00.txt")

print("Number of frames:", len(poses))

translations = poses[:, :3, 3]

x = translations[:, 0]
y = translations[:, 1]
z = translations[:, 2]

# --- Motion-based Drift Model ---

estimated = []
error = np.zeros(3)

noise_scale = 0.02       # random noise
drift_scale = 0.01       # motion-based drift

for i in range(len(translations)):
    
    if i == 0:
        estimated.append(translations[i])
        prev_pos = translations[i]
        continue
    
    curr_pos = translations[i]
    
    # motion between steps
    delta = curr_pos - prev_pos
    step_size = np.linalg.norm(delta)
    
    # direction of motion
    if step_size > 0:
        direction = delta / step_size
    else:
        direction = np.zeros(3)
    
    # --- components of drift ---
    
    # 1. random noise
    random_noise = np.random.normal(0, noise_scale, 3)
    
    # 2. motion-based drift (along direction)
    drift = drift_scale * step_size * direction
    
    # cumulative error
    error += random_noise + drift
    
    est_pos = curr_pos + error
    estimated.append(est_pos)
    
    prev_pos = curr_pos

estimated = np.array(estimated)
x_est = estimated[:, 0]
y_est = estimated[:, 1]
z_est = estimated[:, 2]

import matplotlib.pyplot as plt

plt.figure(figsize=(8,6))

# Ground truth
plt.plot(x, z, label="Ground Truth")

# Estimated (with drift)
plt.plot(x_est, z_est, linestyle='--', label="Estimated (Drifted)")

plt.xlabel("X (m)")
plt.ylabel("Z (m)")
plt.title("KITTI Sequence 00: Ground Truth vs Drifted Trajectory")
plt.legend()
plt.axis("equal")
plt.grid()

plt.show()

# --- Convert estimated positions to KITTI pose format ---

estimated_poses = []

for pos in estimated:
    T = np.eye(4)
    T[:3, 3] = pos
    
    # flatten 3x4 part
    pose_flat = T[:3, :].reshape(-1)
    estimated_poses.append(pose_flat)

estimated_poses = np.array(estimated_poses)

# Save
np.savetxt("estimated_kitti_00.txt", estimated_poses)

gt_poses = poses[:, :3, :].reshape(len(poses), -1)
np.savetxt("groundtruth_kitti_00.txt", gt_poses)

# --- ATE COMPUTATION (aligned with your variables) ---

# Ground truth positions
gt = translations   # shape (N, 3)

# Estimated positions
est = estimated     # shape (N, 3)


# --- Alignment (translation only for now) ---
def align_trajectories(gt, est):
    gt_mean = np.mean(gt, axis=0)
    est_mean = np.mean(est, axis=0)
    
    gt_centered = gt - gt_mean
    est_centered = est - est_mean
    
    return gt_centered, est_centered


# --- ATE computation ---
def compute_ate(gt, est):
    errors = np.linalg.norm(gt - est, axis=1)
    rmse = np.sqrt(np.mean(errors**2))
    return rmse, errors


# --- Run ---
gt_aligned, est_aligned = align_trajectories(gt, est)

rmse, errors = compute_ate(gt_aligned, est_aligned)

print("ATE RMSE:", rmse)

plt.figure()
plt.plot(errors)
plt.title("ATE Error over Time")
plt.xlabel("Frame")
plt.ylabel("Error (m)")
plt.grid()
plt.show()