import os
import torch
import numpy as np
from mjlab.envs.base import BaseEnv
from mjlab.utils.rewards import TrackingVelocityReward, ActionSmoothnessPenalty

class MyBotV3FlatEnv(BaseEnv):
    def __init__(self, cfg):
        # 1. 注册模型路径 (指向第二阶段配置的资产)
        self.xml_path = os.path.abspath("assets/robots/mybot_v3/xml/mybot_v3.xml")
        super().__init__(cfg, xml_path=self.xml_path)
        
        # 2. 核心控制参数
        self.action_scale = 0.25
        self.num_actions = 12
        self.num_obs = 48
        
        # 3. 奖励与惩罚项权重配置
        self.reward_scales = {
            "tracking_lin_vel": 1.0,      # 跟踪目标线速度 (让狗往前走)
            "tracking_ang_vel": 0.5,      # 跟踪目标角速度 (保持直线，不乱转)
            "lin_vel_z": -2.0,            # 惩罚 Z 轴速度 (防止上下剧烈颠簸)
            "action_smoothness": -1.0,    # 惩罚动作不平滑 (保护真机电机)
            "dof_vel": -0.01,             # 惩罚过大的关节速度
            "dof_acc": -2.5e-7            # 惩罚过大的关节加速度
        }
        
    def compute_rewards(self):
        # 计算速度跟踪奖励
        lin_vel_error = torch.sum(torch.square(self.commands[:, :2] - self.base_lin_vel[:, :2]), dim=1)
        reward_lin_vel = torch.exp(-lin_vel_error / 0.25) * self.reward_scales["tracking_lin_vel"]
        
        # 计算动作平滑度惩罚 (当前动作与上一帧动作的差值)
        reward_smoothness = torch.sum(torch.square(self.actions - self.last_actions), dim=1) * self.reward_scales["action_smoothness"]
        
        # 汇总总奖励
        self.rew_buf[:] = reward_lin_vel + reward_smoothness
        return self.rew_buf
